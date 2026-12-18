from pathlib import Path
import json
root=Path(__file__).resolve().parents[2]
# key | resource | practical subtopics. Original curated curriculum.
raw='''Internet|https://developer.mozilla.org/en-US/docs/Learn_web_development|HTTP and HTTPS;DNS and URLs;Client-server model;Request and response
HTML|https://developer.mozilla.org/en-US/docs/Web/HTML|Semantic elements;Forms and inputs;Tables and media;Accessibility
CSS|https://developer.mozilla.org/en-US/docs/Web/CSS|Box model;Flexbox;Grid;Responsive layouts
JavaScript|https://developer.mozilla.org/en-US/docs/Web/JavaScript|Variables and functions;DOM events;Promises and async/await;Modules
TypeScript|https://www.typescriptlang.org/docs/|Types and interfaces;Generics;Narrowing;Compiler configuration
React|https://react.dev/learn|Components and props;State and hooks;Routing;Data fetching
Angular|https://angular.dev/tutorials|Components;Dependency injection;Forms;Routing
Vue|https://vuejs.org/guide/introduction.html|Templates;Reactivity;Components;Routing
Git|https://git-scm.com/book/en/v2|Commits and branches;Merge and rebase;Pull requests;Conflict resolution
Java|https://dev.java/learn/|Variables and loops;Methods;Arrays and strings;Exceptions
OOP|https://dev.java/learn/classes-objects/|Classes and objects;Inheritance;Polymorphism;Interfaces and encapsulation
Java Collections|https://dev.java/learn/collections-framework/|Lists and sets;Maps;Iterators;Generics
DSA|https://www.geeksforgeeks.org/dsa/|Arrays and hashing;Trees and graphs;Sorting and searching;Complexity analysis
SQL|https://dev.mysql.com/doc/|SELECT and joins;Grouping;Subqueries;Indexes and transactions
JDBC|https://docs.oracle.com/javase/tutorial/jdbc/|Connections;PreparedStatement;ResultSet;Transactions
Maven|https://maven.apache.org/guides/|POM;Dependencies;Build lifecycle;Packaging
Spring Boot|https://spring.io/guides|Dependency injection;Controllers and services;Configuration;Spring Data
REST API|https://developer.mozilla.org/en-US/docs/Web/HTTP|HTTP methods;Status codes;JSON payloads;Pagination and validation
JPA|https://jakarta.ee/specifications/persistence/|Entities and relationships;Queries;Transactions;Fetching strategies
Authentication|https://cheatsheetseries.owasp.org/|Password hashing;Sessions and cookies;Authorization;CSRF protection
Testing|https://junit.org/junit5/docs/current/user-guide/|Unit tests;Assertions;Integration tests;Test fixtures
Docker|https://docs.docker.com/get-started/|Images and containers;Dockerfile;Volumes and networks;Compose
Linux|https://ubuntu.com/tutorials/command-line-for-beginners|Filesystem;Permissions;Processes;Shell commands
Networking|https://www.cisco.com/|TCP/IP;Subnetting;Routing and switching;DNS and DHCP
Python|https://docs.python.org/3/tutorial/|Data types and loops;Functions;Modules;Exceptions and files
Django|https://docs.djangoproject.com/|Models and ORM;Views and URLs;Templates;Authentication
FastAPI|https://fastapi.tiangolo.com/tutorial/|Routes;Pydantic models;Dependencies;OpenAPI and validation
Node.js|https://nodejs.org/en/learn|Event loop;Modules;File system;HTTP server
Express|https://expressjs.com/en/starter/installing.html|Routing;Middleware;Error handling;REST services
MongoDB|https://www.mongodb.com/docs/|Documents;CRUD;Aggregation;Indexes
Redis|https://redis.io/docs/latest/|Keys and TTL;Data structures;Caching patterns;Persistence
System Design|https://www.geeksforgeeks.org/system-design/|Scalability;Load balancing;Caching;Queues and trade-offs
AWS|https://aws.amazon.com/training/|EC2 and S3;IAM;VPC;CloudWatch
Azure|https://learn.microsoft.com/training/azure/|Virtual machines;Storage;Identity;Virtual networks
Kubernetes|https://kubernetes.io/docs/tutorials/|Pods and deployments;Services;ConfigMaps and secrets;Scaling
Terraform|https://developer.hashicorp.com/terraform/tutorials|Providers and resources;State;Modules;Plan and apply
CI/CD|https://docs.github.com/en/actions|Build workflow;Automated tests;Artifacts;Deployment gates
Monitoring|https://prometheus.io/docs/introduction/overview/|Metrics and logs;Alerts;Dashboards;Service health
Bash|https://www.gnu.org/software/bash/manual/|Variables;Pipes;Loops;Script arguments
Excel|https://support.microsoft.com/excel|Formulas;Pivot tables;Data cleaning;Charts
Statistics|https://www.khanacademy.org/math/statistics-probability|Descriptive statistics;Probability;Distributions;Hypothesis testing
Pandas|https://pandas.pydata.org/docs/getting_started/|DataFrames;Missing values;Joins;Groupby and aggregation
NumPy|https://numpy.org/doc/stable/user/quickstart.html|Arrays;Broadcasting;Vectorization;Linear algebra
Visualization|https://matplotlib.org/stable/tutorials/index.html|Line and bar charts;Distributions;Scatter plots;Chart interpretation
Power BI|https://learn.microsoft.com/training/powerplatform/power-bi|Power Query;Data models;DAX;Reports
Machine Learning|https://scikit-learn.org/stable/tutorial/index.html|Regression and classification;Clustering;Feature engineering;Cross-validation
Deep Learning|https://pytorch.org/tutorials/|Tensors;Neural networks;Training loops;Regularization
NLP|https://huggingface.co/learn/nlp-course|Tokenization;Embeddings;Transformers;Evaluation
Computer Vision|https://opencv.org/|Image processing;Feature extraction;Classification;Object detection
LLM Applications|https://huggingface.co/learn/nlp-course|Prompt design;Embeddings;Retrieval-augmented generation;Evaluation and safety
MLOps|https://mlflow.org/docs/latest/|Experiment tracking;Model registry;Deployment;Monitoring drift
Data Modeling|https://www.postgresql.org/docs/|Entities and relationships;Normalization;Star schemas;Constraints
ETL|https://airflow.apache.org/docs/|Extract and transform;Data validation;DAG scheduling;Retries
Spark|https://spark.apache.org/docs/latest/|DataFrames;Partitioning;Spark SQL;Distributed jobs
Kafka|https://kafka.apache.org/documentation/|Topics and partitions;Producers and consumers;Consumer groups;Delivery semantics
Data Warehouse|https://cloud.google.com/learn/what-is-a-data-warehouse|Fact and dimension tables;OLAP;Incremental loads;Data quality
Security Basics|https://www.cisa.gov/|CIA triad;Threat modeling;Access control;Security awareness
Cryptography|https://cheatsheetseries.owasp.org/|Hashing;Symmetric encryption;Public-key cryptography;TLS certificates
Web Security|https://owasp.org/www-project-top-ten/|Injection;XSS;Access control;Secure configuration
Security Monitoring|https://www.elastic.co/guide/index.html|Log collection;Detection rules;Alert triage;Incident response
Network Security|https://www.cisco.com/|Firewalls;VPN;Network segmentation;Intrusion detection
Kotlin|https://kotlinlang.org/docs/home.html|Null safety;Classes;Collections;Coroutines
Android|https://developer.android.com/courses|Activities;Compose UI;Lifecycle;Permissions
Mobile Storage|https://developer.android.com/training/data-storage|Preferences;Local databases;Files;Caching
Swift|https://www.swift.org/documentation/|Optionals;Protocols;Structs and classes;Concurrency
SwiftUI|https://developer.apple.com/tutorials/swiftui|Views;State and binding;Navigation;Lists
Dart|https://dart.dev/guides|Types;Classes;Async programming;Collections
Flutter|https://docs.flutter.dev/get-started|Widgets;Layout;State management;Navigation
Accessibility|https://www.w3.org/WAI/fundamentals/|Keyboard navigation;Semantic structure;Contrast;Screen readers
UX Research|https://www.usability.gov/|User interviews;Personas;Journey maps;Usability testing
Figma|https://help.figma.com/|Frames and components;Auto layout;Prototypes;Design tokens
UI Design|https://m3.material.io/|Typography;Color systems;Spacing;Component patterns
Design Systems|https://m3.material.io/|Tokens;Reusable components;Documentation;Consistency
Manual Testing|https://www.istqb.org/|Test cases;Equivalence partitions;Boundary analysis;Defect reports
API Testing|https://learning.postman.com/docs/|Requests and collections;Assertions;Environment variables;Negative tests
Selenium|https://www.selenium.dev/documentation/|Locators;Explicit waits;Browser actions;Page objects
Playwright|https://playwright.dev/docs/intro|Locators;Assertions;Fixtures;Cross-browser tests
Performance Testing|https://jmeter.apache.org/usermanual/index.html|Load models;Response times;Throughput;Bottlenecks
PostgreSQL|https://www.postgresql.org/docs/|Schemas;Indexes;Transactions;Query plans
Database Administration|https://dev.mysql.com/doc/|Users and privileges;Backups;Replication;Query tuning
C++|https://learn.microsoft.com/cpp/|Types and functions;Classes;STL;Memory management
C#|https://learn.microsoft.com/dotnet/csharp/|Types and classes;LINQ;Async;Exceptions
.NET|https://learn.microsoft.com/aspnet/core/|Controllers;Dependency injection;Middleware;Entity Framework
Unity|https://learn.unity.com/|Scenes and objects;Physics;Input;Animation
Game Math|https://www.khanacademy.org/math/linear-algebra|Vectors;Matrices;Transforms;Collision geometry
Graphics|https://learnopengl.com/|Rendering pipeline;Shaders;Textures;Lighting
Solidity|https://docs.soliditylang.org/|Contracts;Storage;Events;Testing and security
Blockchain|https://ethereum.org/developers/docs/|Transactions;Consensus;Wallets;Smart contracts
Web3|https://ethereum.org/developers/docs/|RPC providers;Contract interfaces;Wallet integration;Test networks
Go|https://go.dev/doc/|Structs;Interfaces;Goroutines;Channels
Architecture|https://martinfowler.com/architecture/|Modular design;Layered architecture;Events;Trade-off analysis
Product Analytics|https://support.google.com/analytics/|Funnels;Events;Cohorts;Retention
Technical Writing|https://developers.google.com/tech-writing|Clear sentences;Audience analysis;Procedures;Documentation structure
'''
topics={}
for line in raw.strip().splitlines():
    k,url,sub=line.split('|'); topics[k]={'resource':url,'subtopics':sub.split(';')}
# id | name | category | summary | stages (name:main, main+branch...) | projects | interviews
roles_raw='''java|Java Backend Developer|Development|Build secure server-side applications and reliable APIs with Java.|Foundations:Internet,Java,OOP,Java Collections+DSA,Git;Database and API:SQL,JDBC,Maven,Spring Boot,REST API+JPA;Production:Authentication,Testing,Docker,System Design|Library management REST API;Expense tracker with login;Order management service|Explain HashMap and equals;What is dependency injection?;How do SQL transactions work?;How do you secure a REST endpoint?
fullstack|Java Full Stack Developer|Development|Develop complete web applications with Java backends and modern frontends.|Web foundations:Internet,HTML,CSS+Accessibility,JavaScript,Git;Frontend:TypeScript,React;Backend:Java,OOP+Java Collections,SQL,JDBC,Maven,Spring Boot,REST API+JPA;Delivery:Authentication,Testing,Docker,CI/CD|Student portal;RoleGuide career platform;E-commerce application|Explain browser request lifecycle;How does React state work?;How do you design a relational schema?;What is CORS?
frontend|Frontend Developer|Development|Create responsive, accessible and interactive web interfaces.|Web foundations:Internet,HTML,CSS+Accessibility,JavaScript,Git;Modern frontend:TypeScript,React+Vue+Angular,REST API;Quality and delivery:Testing,Playwright,CI/CD|Personal portfolio;Weather dashboard;Accessible shopping interface|Explain event bubbling;How does CSS grid differ from flexbox?;What are React hooks?;How do you improve accessibility?
python|Python Backend Developer|Development|Build APIs, automation and data-driven services using Python.|Foundations:Internet,Python,OOP+DSA,Git;Backend:SQL,Django+FastAPI,REST API,Authentication,Redis;Deployment:Testing,Docker,CI/CD,System Design|Task management API;Book recommendation service;Job tracker backend|Explain Python generators;What is middleware?;How do you validate request data?;When should caching be used?
node|Node.js Backend Developer|Development|Create asynchronous server applications with JavaScript or TypeScript.|Foundations:Internet,JavaScript,TypeScript,Git;Backend:Node.js,Express,REST API,SQL+MongoDB,Authentication,Redis;Deployment:Testing,Docker,CI/CD,System Design|Realtime chat service;Blog API;Inventory management backend|Explain event loop;What is Express middleware?;How do promises handle errors?;When would you use a document database?
software|Software Development Engineer|Development|Solve computing problems and design maintainable software systems.|Foundations:Java+Python+C++,OOP,DSA,Git;Engineering:SQL,REST API,Testing,Architecture;Delivery:Linux,Docker,CI/CD,System Design|Command-line task manager;URL shortener;Collaborative task platform|Compare arrays and linked lists;Explain SOLID principles;How do you test a component?;Design a URL shortener
cloud|Cloud Engineer|Cloud & Infrastructure|Design and operate scalable cloud infrastructure.|Foundations:Linux,Networking,Bash+Python,Git;Cloud:AWS+Azure,Security Basics,Docker,Terraform;Operations:Kubernetes,CI/CD,Monitoring,System Design|Deploy a web app on a VM;Build a private network;Automate a cloud environment|What is a VPC?;Explain IAM least privilege;How do availability zones work?;What is infrastructure as code?
devops|DevOps Engineer|Cloud & Infrastructure|Automate delivery, infrastructure and service reliability.|Foundations:Linux,Networking,Bash+Python,Git;Automation:CI/CD,Docker,Terraform,AWS+Azure;Operations:Kubernetes,Monitoring,Security Basics,System Design|CI pipeline for Java;Dockerized application;Kubernetes monitoring lab|Explain CI versus CD;How do containers differ from VMs?;What does Terraform state store?;How do rolling deployments work?
data|Data Analyst|Data & AI|Turn raw data into dashboards and actionable business insights.|Foundations:Excel,SQL,Statistics,Python;Analysis:Pandas,NumPy,Visualization,Data Modeling;Reporting:Power BI,Product Analytics|Sales dashboard;Student performance analysis;Customer retention report|Explain SQL joins;How do you handle missing data?;What is a pivot table?;How do you explain an outlier?
scientist|Data Scientist|Data & AI|Use statistics and machine learning to solve business problems.|Foundations:Python,SQL,Statistics,NumPy+Pandas;Modeling:Visualization,Machine Learning,Deep Learning+NLP;Production:Git,MLOps,REST API|Customer churn model;Demand forecasting;Document classification|Explain overfitting;What is cross-validation?;Precision versus recall?;How do you avoid data leakage?
ai|AI/ML Engineer|Data & AI|Train, deploy and evaluate intelligent systems.|Foundations:Python,Statistics,NumPy+Pandas,Git,SQL;Models:Machine Learning,Deep Learning,NLP+Computer Vision,LLM Applications;Delivery:REST API,Docker,MLOps,Monitoring|Crop recommendation model;Image classifier;Document question-answering app|Explain gradient descent;How do you evaluate a classifier?;What are embeddings?;How do you monitor model drift?
dataengineer|Data Engineer|Data & AI|Build reliable pipelines and storage systems for analytics.|Foundations:Python,SQL,Linux,Git,Data Modeling;Pipelines:ETL,Data Warehouse,Spark,Kafka;Operations:Docker,AWS+Azure,Monitoring|Batch ETL pipeline;Streaming event pipeline;Analytics warehouse|Explain partitioning;Batch versus streaming?;What is idempotency?;How do you validate data quality?
security|Cybersecurity Analyst|Security & Networks|Protect systems through risk assessment, monitoring and defensive controls.|Foundations:Networking,Linux,Security Basics,Python+Cryptography;Defensive security:Network Security,Web Security,Authentication,Security Monitoring;Operations:Monitoring,AWS+Azure|Security log dashboard;Secure web app review;Incident response tabletop report|Explain CIA triad;What is least privilege?;How do you triage an alert?;How do parameterized queries prevent injection?
network|Network Engineer|Security & Networks|Configure and maintain secure, reliable computer networks.|Foundations:Networking,Linux,Bash+Python;Network operations:Network Security,Cryptography,Monitoring;Cloud networks:AWS+Azure,Terraform|Subnet planning lab;Network monitoring dashboard;Cloud network diagram|Explain TCP vs UDP;How does DNS work?;What is subnetting?;What is VLAN segmentation?
android|Android Developer|Mobile & Design|Develop native Android applications with Kotlin.|Foundations:Kotlin,Java+OOP,Git;Mobile UI:Android,Accessibility,REST API,Mobile Storage;Delivery:Authentication,Testing,CI/CD|Habit tracker;Offline notes;Campus events app|Explain activity lifecycle;What are coroutines?;How do you store offline data?;How does Compose manage state?
ios|iOS Developer|Mobile & Design|Develop native Apple mobile applications using Swift.|Foundations:Swift,OOP,Git;Mobile UI:SwiftUI,Accessibility,REST API,Authentication;Delivery:Testing,CI/CD|Expense tracker;Recipe browser;Study planner|Explain optionals;What is state binding?;How do you handle asynchronous requests?;What is a protocol?
flutter|Flutter Developer|Mobile & Design|Build cross-platform mobile interfaces and apps.|Foundations:Dart,OOP,Git;Mobile UI:Flutter,Accessibility,REST API,Mobile Storage;Delivery:Authentication,Testing,CI/CD|Campus marketplace;Weather app;Offline study planner|Explain stateless and stateful widgets;How do you manage navigation?;What is a Future?;How do you test widgets?
ux|UI/UX Designer|Mobile & Design|Design usable products through research, prototyping and visual systems.|Discovery:UX Research,Product Analytics;Design:Figma,UI Design,Accessibility,Design Systems;Handoff:HTML+CSS,Technical Writing|Campus app usability study;Mobile design system;Checkout redesign|How do you conduct usability tests?;What is a design token?;How do you validate a prototype?;How do you design accessible interfaces?
qa|QA / Test Automation Engineer|Development|Ensure software quality through structured testing and automation.|Foundations:Manual Testing,Git,Java+Python+JavaScript,SQL;Automation:Testing,API Testing,Selenium+Playwright,Performance Testing;Delivery:CI/CD,Docker|Test plan for student portal;API regression suite;Browser automation suite|Explain boundary value analysis;What is a flaky test?;How do you test REST APIs?;Explain regression testing
 dba|Database Administrator|Data & AI|Maintain database integrity, availability and performance.|Foundations:SQL,Data Modeling,Linux,Networking;Database operations:PostgreSQL,Database Administration,Security Basics;Reliability:Monitoring,Bash+Python,AWS+Azure|Backup and restore lab;Query tuning report;Database access control demo|What is normalization?;How do indexes work?;Explain transaction isolation;How do you restore backups?
dotnet|.NET Backend Developer|Development|Build maintainable web services using C# and ASP.NET Core.|Foundations:C#,OOP,Git,SQL;Backend:.NET,REST API,Authentication,Redis;Delivery:Testing,Docker,CI/CD,System Design|Inventory API;Booking system;Employee portal|What is LINQ?;Explain dependency injection;What is async/await?;How do you use middleware?
game|Game Developer|Development|Create interactive games and gameplay systems.|Foundations:C#+C++,OOP,Game Math,Git;Game development:Unity,Graphics,UI Design;Delivery:Testing,Performance Testing,CI/CD|2D platformer;Puzzle game;3D obstacle course|Explain frame rate;How does collision detection work?;What is a game loop?;How do you optimize assets?
blockchain|Blockchain Developer|Development|Develop and test decentralized applications and smart contracts.|Foundations:JavaScript,Git,Networking,Cryptography;Blockchain:Blockchain,Solidity,Web3,Web Security;Delivery:Testing,CI/CD|Testnet voting app;Token contract tests;Wallet-connected demo|What is consensus?;What are smart contract events?;How do you test a contract?;What is transaction finality?
architect|Software Architect|Development|Design system structures and make engineering trade-offs.|Foundations:Java+Go+Python,OOP,DSA,Git;Design:Architecture,System Design,SQL+Redis,REST API;Delivery:Security Basics,Docker,Kubernetes,Monitoring,Technical Writing|Architecture decision records;Scalable service blueprint;Modular monolith design|When use microservices?;How do you handle consistency?;What are architecture trade-offs?;How do you document decisions?'''
roles=[]
for line in roles_raw.strip().splitlines():
    rid,name,cat,desc,stages,projects,interview=line.split('|'); rid=rid.strip(); groups=[]
    for stage in stages.split(';'):
        title,seq=stage.split(':',1); rows=[]
        for group in seq.split(','):
            keys=group.replace('C++','CPP').split('+'); keys=[k.replace('CPP','C++') for k in keys]; rows.append([{'skill':key,'level':2 if i else 3,'optional':i>0,'resource':topics[key]['resource'],'subtopics':topics[key]['subtopics']} for i,key in enumerate(keys)])
        groups.append({'title':title,'rows':rows})
    roles.append({'id':rid,'name':name,'category':cat,'description':desc,'stages':groups,'projects':projects.split(';'),'interview':interview.split(';')})
# write static catalog and separate tabular requirements derived from it for server-side calculation
(root/'frontend/data/catalog.json').write_text(json.dumps(roles,ensure_ascii=False,indent=2),encoding='utf-8')
with (root/'backend/data/requirements.tsv').open('w',encoding='utf-8') as f:
    for r in roles:
        for group in r['stages']:
            for row in group['rows']:
                for s in row:
                    f.write('\t'.join([r['id'],s['skill'],str(s['level']), '1' if s['optional'] else '3'])+'\n')
print(len(roles),len(topics),sum(len(row) for r in roles for g in r['stages'] for row in g['rows']))
