import com.sun.net.httpserver.*;
import java.net.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.security.*;
import java.sql.*;
import java.util.*;
import java.util.concurrent.*;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;

public class RoleGuide {
 static final Path ROOT=Path.of("").toAbsolutePath(), FRONTEND=ROOT.resolve("frontend");
 static final SecureRandom RANDOM=new SecureRandom();
 static final Map<String,Session> sessions=new ConcurrentHashMap<>();
 static final Map<String,List<Requirement>> roles=new LinkedHashMap<>();
 static final Map<String,Set<String>> microTopics=new HashMap<>();
 static final Set<String> skills=new TreeSet<>();
 static final Set<String> statuses=Set.of("todo","learning","done","skip");
 static Store store;
 record Requirement(String skill,int level,int weight){}
 record Session(String email,long expires){}
 record Account(String email,String name,String hash){}
 record State(Map<String,Integer> skills,Map<String,String> progress,String goal){}
 interface Store { Account account(String email)throws Exception; boolean create(Account a)throws Exception; State state(String email)throws Exception; void skill(String email,String skill,int level)throws Exception; void progress(String email,String key,String status)throws Exception; void goal(String email,String role)throws Exception; }
 static String env(String key,String fallback){String v=System.getenv(key);return v==null||v.isBlank()?fallback:v;}
 static String b64(byte[] b){return Base64.getUrlEncoder().withoutPadding().encodeToString(b);}
 static String token(){byte[] b=new byte[32];RANDOM.nextBytes(b);return b64(b);}
 static String password(String pass)throws Exception {byte[] salt=new byte[16];RANDOM.nextBytes(salt);return b64(salt)+":"+b64(derive(pass,salt));}
 static byte[] derive(String p,byte[] salt)throws Exception {PBEKeySpec spec=new PBEKeySpec(p.toCharArray(),salt,600000,256);try{return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(spec).getEncoded();}finally{spec.clearPassword();}}
 static boolean verify(String p,String hash)throws Exception {String[] parts=hash.split(":");return MessageDigest.isEqual(Base64.getUrlDecoder().decode(parts[1]),derive(p,Base64.getUrlDecoder().decode(parts[0])));}
 static class FileStore implements Store {
  final Path dir=ROOT.resolve("local-data"); FileStore()throws IOException{Files.createDirectories(dir);}
  Path path(String email)throws Exception{return dir.resolve(b64(MessageDigest.getInstance("SHA-256").digest(email.getBytes(StandardCharsets.UTF_8)))+".properties");}
  Properties read(String email)throws Exception {Properties p=new Properties();Path f=path(email);if(Files.exists(f))try(var in=Files.newInputStream(f)){p.load(in);}return p;}
  void write(String email,Properties p)throws Exception{Path f=path(email),tmp=Files.createTempFile(dir,"save-",".tmp");try{try(var out=Files.newOutputStream(tmp)){p.store(out,"RoleGuide local account");}try{Files.move(tmp,f,StandardCopyOption.REPLACE_EXISTING,StandardCopyOption.ATOMIC_MOVE);}catch(AtomicMoveNotSupportedException e){Files.move(tmp,f,StandardCopyOption.REPLACE_EXISTING);}}finally{Files.deleteIfExists(tmp);}}
  public synchronized Account account(String email)throws Exception{Properties p=read(email);return p.containsKey("hash")?new Account(email,p.getProperty("name"),p.getProperty("hash")):null;}
  public synchronized boolean create(Account a)throws Exception{if(account(a.email())!=null)return false;Properties p=new Properties();p.setProperty("name",a.name());p.setProperty("hash",a.hash());write(a.email(),p);return true;}
  public synchronized State state(String email)throws Exception{Properties p=read(email);Map<String,Integer>s=new TreeMap<>();Map<String,String>q=new TreeMap<>();for(String k:p.stringPropertyNames()){if(k.startsWith("skill."))s.put(k.substring(6),Integer.parseInt(p.getProperty(k)));if(k.startsWith("progress."))q.put(k.substring(9),p.getProperty(k));}return new State(s,q,p.getProperty("goal",""));}
  public synchronized void skill(String e,String k,int v)throws Exception{Properties p=read(e);if(v==0)p.remove("skill."+k);else p.setProperty("skill."+k,""+v);write(e,p);}
  public synchronized void progress(String e,String k,String v)throws Exception{Properties p=read(e);if(v.equals("todo"))p.remove("progress."+k);else p.setProperty("progress."+k,v);write(e,p);}
  public synchronized void goal(String e,String v)throws Exception{Properties p=read(e);p.setProperty("goal",v);write(e,p);}
 }
 static class MySqlStore implements Store {
  final String url=env("DB_URL","jdbc:mysql://localhost:3306/roleguide?createDatabaseIfNotExist=true&serverTimezone=UTC"), user=env("DB_USER","root"), pass=System.getenv().getOrDefault("DB_PASSWORD","");
  Connection conn()throws SQLException{return DriverManager.getConnection(url,user,pass);}
  MySqlStore()throws Exception{Class.forName("com.mysql.cj.jdbc.Driver");try(Connection c=conn();Statement s=c.createStatement()){s.executeUpdate("CREATE TABLE IF NOT EXISTS rg2_students(email VARCHAR(190) PRIMARY KEY, name VARCHAR(100) NOT NULL, password_hash VARCHAR(150) NOT NULL, goal VARCHAR(50) NOT NULL DEFAULT '') CHARACTER SET utf8mb4");s.executeUpdate("CREATE TABLE IF NOT EXISTS rg2_skills(email VARCHAR(190), skill VARCHAR(100), level INT NOT NULL, PRIMARY KEY(email,skill), FOREIGN KEY(email) REFERENCES rg2_students(email) ON DELETE CASCADE) CHARACTER SET utf8mb4");s.executeUpdate("CREATE TABLE IF NOT EXISTS rg2_progress(email VARCHAR(190), topic VARCHAR(150), status VARCHAR(15) NOT NULL, PRIMARY KEY(email,topic), FOREIGN KEY(email) REFERENCES rg2_students(email) ON DELETE CASCADE) CHARACTER SET utf8mb4");}}
  public Account account(String email)throws Exception{try(Connection c=conn();PreparedStatement p=c.prepareStatement("SELECT name,password_hash FROM rg2_students WHERE email=?")){p.setString(1,email);try(ResultSet r=p.executeQuery()){return r.next()?new Account(email,r.getString(1),r.getString(2)):null;}}}
  public boolean create(Account a)throws Exception{try(Connection c=conn();PreparedStatement p=c.prepareStatement("INSERT INTO rg2_students(email,name,password_hash) VALUES(?,?,?)")){p.setString(1,a.email());p.setString(2,a.name());p.setString(3,a.hash());p.executeUpdate();return true;}catch(SQLIntegrityConstraintViolationException e){return false;}}
  public State state(String e)throws Exception{Map<String,Integer>s=new TreeMap<>();Map<String,String>q=new TreeMap<>();String goal="";try(Connection c=conn()){try(PreparedStatement p=c.prepareStatement("SELECT skill,level FROM rg2_skills WHERE email=?")){p.setString(1,e);try(ResultSet r=p.executeQuery()){while(r.next())s.put(r.getString(1),r.getInt(2));}}try(PreparedStatement p=c.prepareStatement("SELECT topic,status FROM rg2_progress WHERE email=?")){p.setString(1,e);try(ResultSet r=p.executeQuery()){while(r.next())q.put(r.getString(1),r.getString(2));}}try(PreparedStatement p=c.prepareStatement("SELECT goal FROM rg2_students WHERE email=?")){p.setString(1,e);try(ResultSet r=p.executeQuery()){if(r.next())goal=r.getString(1);}}}return new State(s,q,goal);}
  void update(String sql,Object...args)throws SQLException{try(Connection c=conn();PreparedStatement p=c.prepareStatement(sql)){for(int i=0;i<args.length;i++)p.setObject(i+1,args[i]);p.executeUpdate();}}
  public void skill(String e,String k,int v)throws Exception{if(v==0)update("DELETE FROM rg2_skills WHERE email=? AND skill=?",e,k);else update("INSERT INTO rg2_skills(email,skill,level) VALUES(?,?,?) ON DUPLICATE KEY UPDATE level=?",e,k,v,v);}
  public void progress(String e,String k,String v)throws Exception{if(v.equals("todo"))update("DELETE FROM rg2_progress WHERE email=? AND topic=?",e,k);else update("INSERT INTO rg2_progress(email,topic,status) VALUES(?,?,?) ON DUPLICATE KEY UPDATE status=?",e,k,v,v);}
  public void goal(String e,String v)throws Exception{update("UPDATE rg2_students SET goal=? WHERE email=?",v,e);}
 }
 static String quote(String s){StringBuilder b=new StringBuilder("\"");for(char c:s.toCharArray()){switch(c){case '"'->b.append("\\\"");case '\\'->b.append("\\\\");case '\n'->b.append("\\n");case '\r'->b.append("\\r");case '\t'->b.append("\\t");default->{if(c<32)b.append(String.format("\\u%04x",(int)c));else b.append(c);}}}return b.append('"').toString();}
 static String json(Object o){if(o==null)return "null";if(o instanceof String s)return quote(s);if(o instanceof Number||o instanceof Boolean)return o.toString();if(o instanceof Map<?,?> m){StringJoiner j=new StringJoiner(",","{","}");m.forEach((k,v)->j.add(quote(k.toString())+":"+json(v)));return j.toString();}if(o instanceof Collection<?> c){StringJoiner j=new StringJoiner(",","[","]");for(Object x:c)j.add(json(x));return j.toString();}throw new IllegalArgumentException("JSON type");}
 static void send(HttpExchange x,int code,String type,byte[] bytes)throws IOException{x.getResponseHeaders().set("Content-Type",type);x.getResponseHeaders().set("X-Content-Type-Options","nosniff");x.getResponseHeaders().set("Cache-Control","no-store");x.sendResponseHeaders(code,bytes.length);try(var out=x.getResponseBody()){out.write(bytes);}}
 static void reply(HttpExchange x,int code,Object o)throws IOException{send(x,code,"application/json; charset=utf-8",json(o).getBytes(StandardCharsets.UTF_8));}
 static class Problem extends RuntimeException{final int code;Problem(int c,String m){super(m);code=c;}}
 static void require(boolean condition,int code,String message){if(!condition)throw new Problem(code,message);}
 static Map<String,String> form(HttpExchange x)throws IOException{byte[] bytes=x.getRequestBody().readNBytes(65537);require(bytes.length<=65536,413,"Request too large");Map<String,String> f=new HashMap<>();for(String part:new String(bytes,StandardCharsets.UTF_8).split("&")){String[] a=part.split("=",2);if(a.length==2)f.put(URLDecoder.decode(a[0],StandardCharsets.UTF_8),URLDecoder.decode(a[1],StandardCharsets.UTF_8));}return f;}
 static String cookie(HttpExchange x){String h=x.getRequestHeaders().getFirst("Cookie");if(h!=null)for(String c:h.split(";")){c=c.trim();if(c.startsWith("RGSESSION="))return c.substring(10);}return "";}
 static String loggedIn(HttpExchange x){Session s=sessions.get(cookie(x));require(s!=null&&s.expires()>System.currentTimeMillis(),401,"Please sign in first.");return s.email();}
 static void session(HttpExchange x,String email){sessions.entrySet().removeIf(e->e.getValue().expires()<System.currentTimeMillis());sessions.remove(cookie(x));String t=token();sessions.put(t,new Session(email,System.currentTimeMillis()+86400000));x.getResponseHeaders().add("Set-Cookie","RGSESSION="+t+"; Path=/; HttpOnly; SameSite=Strict; Max-Age=86400");}
 static Map<String,Object> me(String email)throws Exception{Account a=store.account(email);State s=store.state(email);return Map.of("name",a.name(),"email",email,"skills",s.skills(),"progress",s.progress(),"goal",s.goal());}
 static List<Map<String,Object>> recommendations(State s){List<Map<String,Object>> out=new ArrayList<>();for(var e:roles.entrySet()){double score=0,total=0;List<String> missing=new ArrayList<>(),met=new ArrayList<>();for(Requirement r:e.getValue()){int level=s.skills().getOrDefault(r.skill(),0);score+=Math.min(1.0,level/(double)r.level())*r.weight();total+=r.weight();if(level<r.level())missing.add(r.skill());else met.add(r.skill());}out.add(Map.of("id",e.getKey(),"percentage",(int)Math.round(score*100/total),"missing",missing,"met",met));}out.sort((a,b)->Integer.compare((int)b.get("percentage"),(int)a.get("percentage")));return out;}
 static void api(HttpExchange x)throws Exception{String p=x.getRequestURI().getPath(),method=x.getRequestMethod();boolean get=method.equals("GET");require(get||method.equals("POST"),405,"Method not allowed");if(!get)require("1".equals(x.getRequestHeaders().getFirst("X-RoleGuide")),403,"Invalid request");Map<String,String> f=get?Map.of():form(x);
  if(p.equals("/api/health")&&get){reply(x,200,Map.of("ok",true,"storage",store instanceof MySqlStore?"mysql":"local","roles",roles.size(),"aiConfigured",Interview.configured()));return;}
  if((p.equals("/api/register")||p.equals("/api/login"))&&!get){String e=f.getOrDefault("email","").trim().toLowerCase(Locale.ROOT),pw=f.getOrDefault("password",""),n=f.getOrDefault("name","").trim();require(e.length()<=190&&e.matches("[^\\s@]+@[^\\s@]+\\.[^\\s@]+")&&pw.length()>=8&&pw.length()<=128,400,"Enter a valid email and password (8–128 characters).");if(p.endsWith("register")){require(!n.isBlank()&&n.length()<=100,400,"Enter your name (1–100 characters).");require(store.create(new Account(e,n,password(pw))),409,"Email is already registered.");}else{Account a=store.account(e);require(a!=null&&verify(pw,a.hash()),401,"Invalid email or password.");}session(x,e);reply(x,200,me(e));return;}
  String e=loggedIn(x);
  if(p.startsWith("/api/interview/")){Interview.route(x,p,e,get,f);return;}
  if(p.equals("/api/me")&&get){reply(x,200,me(e));return;}
  if(p.equals("/api/recommendations")&&get){reply(x,200,recommendations(store.state(e)));return;}
  if(p.equals("/api/logout")&&!get){sessions.remove(cookie(x));x.getResponseHeaders().add("Set-Cookie","RGSESSION=; Path=/; HttpOnly; SameSite=Strict; Max-Age=0");reply(x,200,Map.of("ok",true));return;}
  if(p.equals("/api/skill")&&!get){String k=f.getOrDefault("skill","");int v;try{v=Integer.parseInt(f.getOrDefault("level","-1"));}catch(NumberFormatException ex){v=-1;}require(skills.contains(k)&&v>=0&&v<=3,400,"Invalid skill or level.");store.skill(e,k,v);}
  else if(p.equals("/api/progress")&&!get){String role=f.getOrDefault("role",""),k=f.getOrDefault("skill",""),v=f.getOrDefault("status","");require(roles.containsKey(role)&&(roles.get(role).stream().anyMatch(r->r.skill().equals(k))||microTopics.getOrDefault(role,Set.of()).contains(k))&&statuses.contains(v),400,"Invalid topic or status.");store.progress(e,role+"|"+k,v);}
  else if(p.equals("/api/goal")&&!get){String r=f.getOrDefault("role","");require(r.isEmpty()||roles.containsKey(r),400,"Invalid role.");store.goal(e,r);}
  else throw new Problem(404,"API not found");reply(x,200,me(e));
 }
 static void handle(HttpExchange x){try{String p=x.getRequestURI().getPath();if(p.startsWith("/api/")){api(x);return;}require(x.getRequestMethod().equals("GET"),405,"Method not allowed");if(p.equals("/"))p="/index.html";require(Set.of("/index.html","/js/app.js","/css/style.css","/data/catalog.json").contains(p),404,"Page not found");String type=p.endsWith(".html")?"text/html":p.endsWith(".js")?"text/javascript":p.endsWith(".css")?"text/css":"application/json";x.getResponseHeaders().set("Content-Security-Policy","default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'; form-action 'self'");send(x,200,type+"; charset=utf-8",Files.readAllBytes(FRONTEND.resolve(p.substring(1))));}catch(Problem e){try{reply(x,e.code,Map.of("message",e.getMessage()));}catch(IOException ignored){}}catch(Exception e){System.err.println(e);try{reply(x,500,Map.of("message","Server error. Check the CMD window."));}catch(IOException ignored){}}finally{x.close();}}
 public static void main(String[] args)throws Exception{Interview.init();for(String line:Files.readAllLines(ROOT.resolve("backend/data/requirements.tsv"),StandardCharsets.UTF_8)){String[] a=line.split("\t");roles.computeIfAbsent(a[0],k->new ArrayList<>()).add(new Requirement(a[1],Integer.parseInt(a[2]),Integer.parseInt(a[3])));skills.add(a[1]);}for(String line:Files.readAllLines(ROOT.resolve("backend/data/microprogress.tsv"),StandardCharsets.UTF_8)){String[] a=line.split("\t");microTopics.computeIfAbsent(a[0],k->new HashSet<>()).add(a[1]);}store=Arrays.asList(args).contains("--mysql")?new MySqlStore():new FileStore();int port=Integer.parseInt(env("RG_PORT","8080"));HttpServer server=HttpServer.create(new InetSocketAddress("127.0.0.1",port),0);server.createContext("/",RoleGuide::handle);server.setExecutor(Executors.newFixedThreadPool(8));server.start();System.out.println("RoleGuide V7 | "+roles.size()+" career roadmaps | "+(store instanceof MySqlStore?"MySQL":"Local file storage"));System.out.println("Interview AI: "+(Interview.configured()?"configured ("+Interview.model+")":"not configured - set GEMINI_API_KEY"));System.out.println("Open http://localhost:"+port+"  (Ctrl+C to stop)");}
}
