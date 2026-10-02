
from backend.database import get_db_connection

roadmaps = {
    "Data Analyst": [
        (1, "Programming Fundamentals", "Python Basics", "Python",
         "Basic computer knowledge", "Create a basic calculator"),
        (2, "Data Handling", "NumPy and Pandas", "Pandas",
         "Python basics", "Analyze a student dataset"),
        (3, "Database Skills", "SQL Queries and Joins", "SQL",
         "Basic data concepts", "Create and analyze a sales database"),
        (4, "Data Cleaning", "Missing values and data preprocessing", "Data Analysis",
         "Python and Pandas", "Clean a real-world CSV dataset"),
        (5, "Data Visualization", "Charts and dashboards", "Data Visualization",
         "Cleaned datasets", "Build a sales performance dashboard"),
        (6, "Statistics", "Descriptive statistics and correlation", "Statistics",
         "Basic mathematics", "Perform an exploratory data analysis"),
        (7, "Portfolio Project", "End-to-end data analysis", "Data Analysis",
         "SQL, Python and visualization", "Analyze and present business data")
    ],

    "Data Scientist": [
        (1, "Programming Fundamentals", "Python programming", "Python",
         "Basic computer knowledge", "Build a Python-based data project"),
        (2, "Mathematics and Statistics", "Probability, statistics and linear algebra", "Statistics",
         "Basic mathematics", "Analyze a dataset using statistics"),
        (3, "Data Analysis", "NumPy, Pandas and EDA", "Pandas",
         "Python basics", "Explore a student performance dataset"),
        (4, "Database Fundamentals", "SQL and data extraction", "SQL",
         "Basic data concepts", "Analyze data from a relational database"),
        (5, "Machine Learning", "Regression, classification and clustering", "Machine Learning",
         "Python, statistics and data analysis", "Build a student score prediction model"),
        (6, "Model Evaluation", "Train-test split and model metrics", "Scikit-learn",
         "Basic machine learning", "Compare multiple ML models"),
        (7, "End-to-End Project", "Model development and deployment basics", "Machine Learning",
         "Data preparation and model evaluation", "Build a customer churn prediction application")
    ],
    "AI Engineer": [
        (1, "Programming Fundamentals", "Python programming", "Python",
         "Basic computer knowledge", "Build a Python automation tool"),
        (2, "Mathematics for AI", "Linear algebra, probability and statistics", "Statistics",
         "Basic mathematics", "Create a mathematical data analysis project"),
        (3, "Data Processing", "NumPy, Pandas and data preprocessing", "Pandas",
         "Python basics", "Build a data preprocessing pipeline"),
        (4, "Machine Learning", "Regression, classification and clustering", "Machine Learning",
         "Python and mathematics", "Build a prediction model"),
        (5, "Deep Learning", "Neural networks and deep learning fundamentals", "Deep Learning",
         "Machine learning basics", "Build an image classification model"),
        (6, "Generative AI", "LLMs, prompt engineering and AI APIs", "Generative AI",
         "Python and AI fundamentals", "Create a document question-answering chatbot"),
        (7, "AI Application Development", "Model integration and deployment", "Python",
         "AI and API fundamentals", "Build and deploy an AI-powered web application")
    ],
    "NLP Engineer": [
        (1, "Programming Fundamentals", "Python programming", "Python",
         "Basic computer knowledge", "Build a text-processing program"),
        (2, "Data Processing", "NumPy and Pandas", "Pandas",
         "Python basics", "Analyze a text dataset"),
        (3, "NLP Fundamentals", "Tokenization, stemming and lemmatization", "NLP",
         "Python basics", "Create a text preprocessing tool"),
        (4, "Text Representation", "Bag of Words and TF-IDF", "NLP",
         "NLP fundamentals", "Build a spam message classifier"),
        (5, "Machine Learning for NLP", "Text classification and sentiment analysis", "Machine Learning",
         "Text representation", "Create a sentiment analysis model"),
        (6, "Deep Learning for NLP", "RNN, LSTM and transformer fundamentals", "Deep Learning",
         "Machine learning and NLP basics", "Build a text classification model using a neural network"),
        (7, "NLP Application", "Model deployment and chatbot development", "NLP",
         "NLP model training", "Develop a customer support chatbot")
    ],

    "Computer Vision Engineer": [
        (1, "Programming Fundamentals", "Python programming", "Python",
         "Basic computer knowledge", "Build an image file organizer"),
        (2, "Image Processing", "Pixels, image formats and transformations", "Computer Vision",
         "Python basics", "Create an image enhancement application"),
        (3, "Computer Vision Fundamentals", "OpenCV and image processing operations", "OpenCV",
         "Python and image basics", "Build a color detection application"),
        (4, "Machine Learning", "Classification and model evaluation", "Machine Learning",
         "Python and basic mathematics", "Build an image classification model"),
        (5, "Deep Learning", "CNN architecture and image recognition", "Deep Learning",
         "Machine learning basics", "Classify images using a CNN"),
        (6, "Object Detection", "Object detection and image segmentation", "Computer Vision",
         "CNN fundamentals", "Build a basic object detection application"),
        (7, "Computer Vision Application", "Model integration and deployment", "Computer Vision",
         "Computer vision model training", "Create a real-time object detection demo")
    ],
    
    "Software Developer": [
        (1, "Programming Fundamentals", "Python or Java fundamentals", "Python",
         "Basic computer knowledge", "Build a command-line application"),
        (2, "Data Structures", "Arrays, lists, stacks and queues", "Data Structures",
         "Programming fundamentals", "Build a basic task manager"),
        (3, "Algorithms", "Searching, sorting and complexity", "Algorithms",
         "Data structures", "Implement sorting and searching algorithms"),
        (4, "Database Fundamentals", "SQL and relational databases", "SQL",
         "Basic programming", "Create a student management database"),
        (5, "Software Engineering", "OOP, Git and software design", "Software Engineering",
         "Programming and data structures", "Build a modular application"),
        (6, "Testing and APIs", "Unit testing and REST API basics", "API Development",
         "Software development fundamentals", "Build and test a REST API"),
        (7, "Portfolio Project", "End-to-end software development", "Software Development",
         "Programming, databases and testing", "Build a complete project and document it")
    ],

    "Full Stack Developer": [
        (1, "Web Fundamentals", "HTML, CSS and JavaScript", "Web Development",
         "Basic computer knowledge", "Create a personal portfolio website"),
        (2, "Frontend Development", "DOM, responsive design and Bootstrap", "Frontend Development",
         "HTML, CSS and JavaScript", "Build a responsive dashboard"),
        (3, "Backend Development", "Python and Flask fundamentals", "Python",
         "Basic programming", "Build a simple Flask application"),
        (4, "Database Development", "MySQL, CRUD and joins", "SQL",
         "Backend fundamentals", "Create a student management system"),
        (5, "API Integration", "REST APIs and JSON", "API Development",
         "Frontend and backend basics", "Connect frontend to a Flask API"),
        (6, "Authentication and Deployment", "Login, security basics and deployment", "Web Development",
         "Full stack fundamentals", "Deploy a login-based application"),
        (7, "Full Stack Project", "Complete web application development", "Web Development",
         "Frontend, backend and database skills", "Build a job portal web application")
    ],

    "Backend Developer": [
        (1, "Programming Fundamentals", "Python programming and OOP", "Python",
         "Basic computer knowledge", "Build a command-line application"),
        (2, "Backend Framework", "Flask or Django fundamentals", "Python",
         "Python basics", "Build a basic web API"),
        (3, "Database Skills", "SQL, joins and database design", "SQL",
         "Basic data concepts", "Build a database-backed application"),
        (4, "API Development", "REST APIs and HTTP methods", "API Development",
         "Backend framework basics", "Create a CRUD API"),
        (5, "Authentication", "Sessions, tokens and access control", "Web Development",
         "API fundamentals", "Build a secure login API"),
        (6, "Testing and Deployment", "API testing and deployment basics", "Software Testing",
         "Backend development", "Test and deploy a REST API"),
        (7, "Backend Project", "Scalable backend application fundamentals", "Backend Development",
         "APIs, databases and testing", "Build a backend service for a placement portal")
    ],

    "Cloud Engineer": [
        (1, "IT Fundamentals", "Operating systems and networking basics", "Networking",
         "Basic computer knowledge", "Explore Linux commands and network tools"),
        (2, "Linux and Scripting", "Linux administration and Python scripting", "Python",
         "Basic computer knowledge", "Automate a file backup task"),
        (3, "Networking", "IP, DNS, HTTP and firewalls", "Networking",
         "Basic operating system knowledge", "Create a basic network diagram"),
        (4, "Cloud Fundamentals", "Cloud services and deployment models", "Cloud Computing",
         "Networking and Linux basics", "Deploy a static website to a cloud platform"),
        (5, "Cloud Infrastructure", "Virtual machines, storage and networking", "Cloud Computing",
         "Cloud fundamentals", "Deploy a virtual machine and configure storage"),
        (6, "Automation and Security", "Infrastructure as code and cloud security basics", "Cloud Computing",
         "Cloud infrastructure basics", "Automate a simple infrastructure setup"),
        (7, "Cloud Project", "Application deployment and monitoring", "Cloud Computing",
         "Cloud infrastructure and automation", "Deploy and monitor a web application")
    ],
    
    "Embedded Systems Engineer": [
        (1, "Electronics Fundamentals", "Voltage, current, circuits and components", "Electronics",
         "Basic mathematics and physics", "Build a simple LED circuit"),
        (2, "C Programming", "C syntax, pointers and memory", "C Programming",
         "Basic programming concepts", "Create a sensor data processing program"),
        (3, "Digital Electronics", "Logic gates, flip-flops and digital circuits", "Digital Electronics",
         "Electronics fundamentals", "Design a simple digital logic circuit"),
        (4, "Microcontrollers", "Microcontroller architecture and GPIO", "Embedded Systems",
         "C programming and digital electronics", "Interface an LED and push button"),
        (5, "Communication Protocols", "UART, SPI and I2C", "Embedded Systems",
         "Microcontroller basics", "Connect a sensor using I2C"),
        (6, "Real-Time Systems", "Interrupts, timers and RTOS basics", "Embedded Systems",
         "Microcontroller programming", "Build a timer-based embedded application"),
        (7, "Embedded Project", "Hardware-software integration and testing", "Embedded Systems",
         "Microcontrollers and communication protocols", "Build a temperature monitoring system")
    ],

    "VLSI Engineer": [
        (1, "Electronics Fundamentals", "Semiconductors, diodes and transistors", "Electronics",
         "Basic physics and mathematics", "Simulate a basic transistor circuit"),
        (2, "Digital Electronics", "Boolean algebra and logic gates", "Digital Electronics",
         "Electronics fundamentals", "Design a digital logic circuit"),
        (3, "Digital System Design", "Combinational and sequential circuits", "Digital Electronics",
         "Logic gates and Boolean algebra", "Design a counter circuit"),
        (4, "Verilog HDL", "Verilog syntax and RTL design", "Verilog",
         "Digital system design", "Write a Verilog module for a counter"),
        (5, "Simulation and Verification", "Testbenches and waveform analysis", "Verilog",
         "Basic Verilog", "Verify a digital circuit using simulation"),
        (6, "VLSI Design Flow", "Synthesis, timing and physical design basics", "VLSI",
         "RTL design and simulation", "Explore a basic RTL-to-synthesis flow"),
        (7, "VLSI Project", "Digital design and verification", "VLSI",
         "Verilog and simulation", "Design and verify a simple ALU")
    ],

    "IoT Engineer": [
        (1, "Programming Fundamentals", "Python programming basics", "Python",
         "Basic computer knowledge", "Write a program to process sensor values"),
        (2, "Electronics Fundamentals", "Sensors, actuators and circuits", "Electronics",
         "Basic physics", "Connect a sensor to a microcontroller"),
        (3, "Microcontrollers", "Arduino or ESP32 basics", "Embedded Systems",
         "Electronics and programming", "Read sensor data using a microcontroller"),
        (4, "Communication Protocols", "Wi-Fi, MQTT and HTTP", "Networking",
         "Microcontroller basics", "Send sensor data over Wi-Fi"),
        (5, "Data Storage", "Database fundamentals and cloud storage", "SQL",
         "Basic programming and networking", "Store sensor readings in a database"),
        (6, "IoT Application Development", "Dashboards and device integration", "IoT",
         "Sensors, networking and data storage", "Build a live sensor dashboard"),
        (7, "IoT Project", "End-to-end IoT system development", "IoT",
         "Microcontroller and application development", "Create a smart environment monitoring system")
    ],

    "Electronics Design Engineer": [
        (1, "Electronics Fundamentals", "Circuit theory and electronic components", "Electronics",
         "Basic physics and mathematics", "Analyze a simple electronic circuit"),
        (2, "Analog Electronics", "Amplifiers, diodes and transistors", "Electronics",
         "Circuit theory", "Simulate an amplifier circuit"),
        (3, "Digital Electronics", "Logic circuits and digital design", "Digital Electronics",
         "Basic electronics", "Design a digital logic system"),
        (4, "Circuit Simulation", "Electronic design and simulation tools", "Electronics",
         "Analog and digital electronics", "Simulate a power supply circuit"),
        (5, "PCB Design", "Schematic capture and PCB layout", "PCB Design",
         "Circuit design fundamentals", "Create a simple PCB layout"),
        (6, "Testing and Debugging", "Measurement instruments and circuit testing", "Electronics",
         "Circuit design and simulation", "Test and debug a prototype circuit"),
        (7, "Electronics Design Project", "Prototype development and documentation", "Electronics",
         "Circuit design and testing", "Design and test a regulated power supply")
    ],

    "Network Engineer": [
        (1, "Networking Fundamentals", "Network types and topologies", "Networking",
         "Basic computer knowledge", "Draw a small office network diagram"),
        (2, "Network Models", "OSI and TCP/IP models", "Networking",
         "Networking basics", "Map common protocols to network layers"),
        (3, "IP Addressing", "IPv4, subnetting and routing basics", "Networking",
         "TCP/IP fundamentals", "Create an IP addressing plan"),
        (4, "Network Configuration", "Switches, routers and VLAN basics", "Networking",
         "IP addressing", "Configure a simulated small network"),
        (5, "Network Services", "DNS, DHCP and network troubleshooting", "Networking",
         "Network configuration", "Troubleshoot a simulated connectivity issue"),
        (6, "Network Security", "Firewalls and secure network practices", "Cybersecurity",
         "Networking and network services", "Create a basic network security checklist"),
        (7, "Networking Project", "Network design and testing", "Networking",
         "Routing, switching and security basics", "Design and document a small enterprise network")
    ],
    
    "Design Engineer": [
        (1, "Engineering Fundamentals", "Engineering drawing and mechanics basics", "Engineering Design",
         "Basic mathematics and physics", "Draw a simple mechanical component"),
        (2, "Engineering Drawing", "Orthographic and isometric projections", "Engineering Drawing",
         "Basic geometry", "Prepare a component drawing"),
        (3, "CAD Fundamentals", "2D and 3D CAD modeling", "CAD",
         "Engineering drawing", "Create a 3D model of a bracket"),
        (4, "Material Science", "Material properties and selection", "Material Science",
         "Basic physics", "Compare materials for a mechanical component"),
        (5, "Mechanical Design", "Loads, stress and factor of safety", "Mechanical Design",
         "Mechanics and material science", "Design a simple shaft"),
        (6, "Design Validation", "Simulation and design verification basics", "Engineering Design",
         "CAD and mechanical design", "Evaluate a component under load"),
        (7, "Design Project", "Complete product design workflow", "Engineering Design",
         "CAD and design fundamentals", "Design a small mechanical assembly")
    ],

    "CAD Engineer": [
        (1, "Engineering Drawing", "Drawing standards and projections", "Engineering Drawing",
         "Basic geometry", "Create orthographic drawings"),
        (2, "CAD Software Basics", "CAD interface, sketching and constraints", "CAD",
         "Engineering drawing", "Create a 2D mechanical part"),
        (3, "3D Modeling", "Extrusion, revolve and feature-based modeling", "CAD",
         "CAD basics", "Model a mechanical component in 3D"),
        (4, "Assembly Design", "Assembly constraints and component fitting", "CAD",
         "3D modeling", "Create a simple mechanical assembly"),
        (5, "Technical Documentation", "Dimensions, tolerances and drawing sheets", "Engineering Drawing",
         "3D modeling", "Prepare a manufacturing drawing"),
        (6, "Advanced CAD", "Parametric modeling and design changes", "CAD",
         "Assembly and documentation", "Create a configurable part model"),
        (7, "CAD Project", "End-to-end CAD design and documentation", "CAD",
         "Modeling, assembly and drafting", "Design and document a small machine assembly")
    ],

    "Production Engineer": [
        (1, "Manufacturing Fundamentals", "Manufacturing processes and materials", "Manufacturing",
         "Basic mechanical engineering", "Compare common manufacturing processes"),
        (2, "Engineering Drawing", "Reading manufacturing drawings", "Engineering Drawing",
         "Basic geometry", "Interpret a component drawing"),
        (3, "Production Processes", "Casting, machining and forming", "Manufacturing",
         "Manufacturing fundamentals", "Prepare a process selection report"),
        (4, "Production Planning", "Routing, scheduling and workflow", "Production Planning",
         "Manufacturing processes", "Create a simple production schedule"),
        (5, "Quality Fundamentals", "Inspection and process quality basics", "Quality Control",
         "Production process knowledge", "Prepare a quality inspection checklist"),
        (6, "Lean Manufacturing", "5S, waste reduction and process improvement", "Manufacturing",
         "Production planning", "Analyze a workflow for improvement"),
        (7, "Production Project", "Production process analysis and optimization", "Production Planning",
         "Manufacturing and quality fundamentals", "Create a production improvement plan")
    ],

    "Quality Engineer": [
        (1, "Quality Fundamentals", "Quality principles and product specifications", "Quality Control",
         "Basic engineering knowledge", "Prepare a product quality checklist"),
        (2, "Engineering Measurements", "Measurement instruments and tolerances", "Metrology",
         "Basic mathematics", "Measure and record sample component dimensions"),
        (3, "Statistical Quality Control", "Mean, variation and control charts", "Statistics",
         "Basic statistics", "Analyze a sample quality dataset"),
        (4, "Inspection Methods", "Sampling and inspection techniques", "Quality Control",
         "Measurement fundamentals", "Create an inspection plan"),
        (5, "Root Cause Analysis", "5 Whys and fishbone diagrams", "Quality Control",
         "Quality fundamentals", "Analyze a sample manufacturing defect"),
        (6, "Quality Systems", "Quality documentation and ISO 9001 basics", "Quality Management",
         "Inspection and process quality", "Prepare a sample quality audit checklist"),
        (7, "Quality Project", "Defect analysis and process improvement", "Quality Control",
         "Statistics and root cause analysis", "Build a defect analysis report")
    ],

    "Automobile Engineer": [
        (1, "Automotive Fundamentals", "Vehicle systems and components", "Automotive Engineering",
         "Basic mechanical engineering", "Prepare a vehicle systems diagram"),
        (2, "Engineering Mechanics", "Force, motion and basic dynamics", "Engineering Mechanics",
         "Basic mathematics and physics", "Analyze a simple vehicle motion problem"),
        (3, "Automotive Systems", "Engine, transmission and braking systems", "Automotive Engineering",
         "Automotive fundamentals", "Compare different vehicle powertrains"),
        (4, "Vehicle Design", "Chassis and basic vehicle design", "Automotive Engineering",
         "Mechanics and engineering drawing", "Create a basic chassis layout"),
        (5, "Electric Vehicles", "EV components, batteries and motors", "Electric Vehicles",
         "Electrical and automotive fundamentals", "Prepare an EV component selection report"),
        (6, "Vehicle Testing", "Performance, safety and testing fundamentals", "Automotive Engineering",
         "Automotive systems", "Analyze a sample vehicle performance dataset"),
        (7, "Automotive Project", "Vehicle system design and analysis", "Automotive Engineering",
         "Vehicle systems and testing", "Develop a conceptual electric vehicle design")
    ],
    
    "Site Engineer": [
        (1, "Civil Engineering Fundamentals", "Construction materials and basic concepts", "Civil Engineering",
         "Basic mathematics and physics", "Prepare a construction material comparison"),
        (2, "Engineering Drawing", "Building plans and drawing interpretation", "Engineering Drawing",
         "Basic geometry", "Interpret a simple building plan"),
        (3, "Surveying", "Levelling and basic surveying techniques", "Surveying",
         "Basic mathematics", "Prepare a sample site survey report"),
        (4, "Construction Methods", "Foundation, masonry and concrete work", "Construction",
         "Civil engineering fundamentals", "Document a sample construction workflow"),
        (5, "Estimation and Measurement", "Quantity measurement and basic estimation", "Estimation",
         "Engineering drawing", "Prepare a basic quantity estimate"),
        (6, "Site Safety and Management", "Safety practices and site coordination", "Construction Management",
         "Construction fundamentals", "Create a site safety checklist"),
        (7, "Site Engineering Project", "Construction planning and site documentation", "Construction Management",
         "Surveying, estimation and construction methods", "Prepare a sample site execution plan")
    ],

    "Structural Engineer": [
        (1, "Structural Engineering Fundamentals", "Loads, supports and structural systems", "Structural Engineering",
         "Basic mathematics and mechanics", "Identify loads in a simple structure"),
        (2, "Engineering Mechanics", "Statics, forces and equilibrium", "Engineering Mechanics",
         "Basic physics and mathematics", "Solve simple beam equilibrium problems"),
        (3, "Strength of Materials", "Stress, strain and bending", "Strength of Materials",
         "Engineering mechanics", "Analyze stress in a simple member"),
        (4, "Structural Analysis", "Beams, trusses and frames", "Structural Engineering",
         "Strength of materials", "Analyze a simply supported beam"),
        (5, "Structural Materials", "Concrete, steel and material properties", "Structural Engineering",
         "Civil engineering fundamentals", "Compare structural material properties"),
        (6, "Structural Design Basics", "Design concepts and code awareness", "Structural Engineering",
         "Structural analysis", "Prepare a conceptual structural design report"),
        (7, "Structural Project", "Structural analysis and design workflow", "Structural Engineering",
         "Mechanics and structural design fundamentals", "Create a conceptual small-building structural analysis")
    ],

    "Planning Engineer": [
        (1, "Construction Fundamentals", "Construction activities and project stages", "Construction Management",
         "Basic civil engineering", "Prepare a construction activity list"),
        (2, "Engineering Drawing", "Reading drawings and project documents", "Engineering Drawing",
         "Basic geometry", "Extract activities from a sample building plan"),
        (3, "Project Planning", "Work breakdown structure and activity sequencing", "Project Management",
         "Construction fundamentals", "Create a work breakdown structure"),
        (4, "Scheduling", "Gantt charts and critical path basics", "Project Management",
         "Project planning fundamentals", "Create a simple project schedule"),
        (5, "Resource Planning", "Labour, equipment and material planning", "Project Management",
         "Scheduling basics", "Prepare a resource allocation plan"),
        (6, "Progress Monitoring", "Schedule tracking and reporting", "Project Management",
         "Scheduling and resource planning", "Prepare a weekly progress report"),
        (7, "Planning Project", "Construction project planning and monitoring", "Project Management",
         "Planning, scheduling and reporting", "Develop a sample construction project plan")
    ],

    "Quantity Surveyor": [
        (1, "Civil Engineering Fundamentals", "Construction materials and building components", "Civil Engineering",
         "Basic mathematics", "Identify components from a building drawing"),
        (2, "Engineering Drawing", "Plan reading and drawing interpretation", "Engineering Drawing",
         "Basic geometry", "Interpret a sample floor plan"),
        (3, "Measurement Techniques", "Length, area and volume calculations", "Estimation",
         "Basic mathematics", "Calculate quantities for simple building elements"),
        (4, "Quantity Estimation", "Quantity takeoff and bill of quantities", "Estimation",
         "Drawing interpretation", "Prepare a basic bill of quantities"),
        (5, "Rate Analysis", "Material, labour and equipment cost analysis", "Estimation",
         "Quantity estimation", "Prepare a sample rate analysis"),
        (6, "Cost Control", "Budgeting and variation tracking", "Construction Management",
         "Estimation and rate analysis", "Create a construction cost tracking sheet"),
        (7, "Quantity Surveying Project", "Complete estimation and cost reporting", "Estimation",
         "Measurement, estimation and cost control", "Prepare a sample project cost estimate")
    ],

    "Project Engineer": [
        (1, "Engineering Fundamentals", "Civil engineering concepts and construction materials", "Civil Engineering",
         "Basic mathematics and physics", "Prepare a construction materials report"),
        (2, "Engineering Drawing", "Drawing interpretation and project specifications", "Engineering Drawing",
         "Basic geometry", "Review a sample construction drawing"),
        (3, "Project Management", "Scope, objectives and work breakdown structure", "Project Management",
         "Construction fundamentals", "Prepare a project charter"),
        (4, "Scheduling and Resources", "Activity scheduling and resource allocation", "Project Management",
         "Project planning basics", "Create a project schedule"),
        (5, "Cost and Quality", "Budget tracking and quality assurance basics", "Construction Management",
         "Project management fundamentals", "Prepare a cost and quality checklist"),
        (6, "Risk and Communication", "Risk registers and project reporting", "Project Management",
         "Planning and scheduling", "Create a project risk register"),
        (7, "Project Engineering", "Integrated construction project coordination", "Project Management",
         "Planning, cost, quality and risk basics", "Develop a sample construction project management plan")
    ],
}



def insert_roadmaps():
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        for career_name, stages in roadmaps.items():
            cursor.execute(
                "SELECT id FROM career_roles WHERE role_name = %s",
                (career_name,)
            )
            career = cursor.fetchone()

            if not career:
                print(f"Career not found: {career_name}")
                continue

            career_id = career[0]

            for stage in stages:
                stage_number, title, topic, skill_name, prerequisite, project = stage

                cursor.execute(
                    "SELECT id FROM skills WHERE skill_name = %s LIMIT 1",
                    (skill_name,)
                )
                skill = cursor.fetchone()
                skill_id = skill[0] if skill else None

                cursor.execute("""
                    INSERT INTO learning_roadmaps
                    (career_id, stage_number, stage_title, topic_name,
                     skill_id, prerequisite, project_idea)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    ON DUPLICATE KEY UPDATE
                        stage_title = VALUES(stage_title),
                        prerequisite = VALUES(prerequisite),
                        project_idea = VALUES(project_idea)
                """, (
                    career_id, stage_number, title, topic,
                    skill_id, prerequisite, project
                ))

            print(f"Roadmap saved: {career_name}")

        connection.commit()
        print("Roadmap insertion completed.")

    except Exception as error:
        connection.rollback()
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    insert_roadmaps()