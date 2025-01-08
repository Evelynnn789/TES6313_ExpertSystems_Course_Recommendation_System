import clips
import logging

# Setup working environment
logging.basicConfig(level=logging.INFO, format='%(message)s')

env = clips.Environment()
router = clips.LoggingRouter()
env.add_router(router)

# Predefined rules for all five majors
course_rules = """
(defrule bia-business-analytics
    (major bia)
    (interest business-analytics)
    =>
    (assert (recommend "Business Intelligence"))
    (assert (recommend "Business Statistical Analysis"))
    (assert (recommend "Data Mining and Machine Learning"))
    (assert (recommend "Data Analytics Fundamentals"))
    (assert (recommend "Enterprise Resource Planning"))
    (assert (recommend "Internet Marketing"))
    (assert (recommend "Cloud Computing"))
    (assert (recommend "Project Management for Business Analysts"))
    (assert (recommend "Data Storytelling"))
    (assert (recommend "Industrial Training"))
)

(defrule ai-machine-learning
    (major ai)
    (interest machine-learning)
    =>
    (assert (recommend "Machine Learning"))
    (assert (recommend "Data Analytics Fundamentals"))
    (assert (recommend "Natural Language Processing"))
    (assert (recommend "Computer Vision"))
    (assert (recommend "Algorithm Design and Analysis"))
    (assert (recommend "Computational Intelligence"))
    (assert (recommend "Expert Systems"))
    (assert (recommend "Parallel Computing"))
    (assert (recommend "Industrial Training"))
)

(defrule st-cybersecurity
    (major st)
    (interest cybersecurity)
    =>
    (assert (recommend "Cybersecurity Law"))
    (assert (recommend "Ethical Hacking and Security Assessment"))
    (assert (recommend "Information Assurance and Security"))
    (assert (recommend "Malware and Intrusion Detection"))
    (assert (recommend "Password Authentication and Biometrics"))
    (assert (recommend "Digital Forensics"))
    (assert (recommend "Applied Cryptography"))
    (assert (recommend "Security Analysis & Vulnerability Assessment"))
    (assert (recommend "Python for Security"))
    (assert (recommend "Industrial Training"))
)

(defrule dcn-networking
    (major dcn)
    (interest networking)
    =>
    (assert (recommend "Internet of Things (IoT) Fundamentals"))
    (assert (recommend "Routing and Switching"))
    (assert (recommend "Network Security and Management"))
    (assert (recommend "High-Speed Networks"))
    (assert (recommend "Mobile and Wireless Communications"))
    (assert (recommend "Real-Time Systems"))
    (assert (recommend "Data Analytics Fundamentals"))
    (assert (recommend "TCP/IP Programming"))
    (assert (recommend "Industrial Training"))
)

(defrule bio-bioinformatics
    (major bio)
    (interest bioinformatics)
    =>
    (assert (recommend "Mathematical Techniques"))
    (assert (recommend "Bioinformatics Programming I"))
    (assert (recommend "Bioinformatics Programming II"))
    (assert (recommend "Bioinformatics Algorithms I"))
    (assert (recommend "Bioinformatics Algorithms II"))
    (assert (recommend "Basic Microbiology"))
    (assert (recommend "Basic Human Genetics"))
    (assert (recommend "Introduction to Molecular Biology"))
    (assert (recommend "Pattern Recognition"))
    (assert (recommend "Industrial Training"))
)
"""

# Load predefined rules
env.build(course_rules)

# Admin functionality
def add_rule():
    print("Adding a new rule.")
    rule_name = input("Enter a unique rule name: ").strip()
    major = input("Enter the major (e.g., bia, ai, st, etc.): ").lower().strip()
    interest = input("Enter the interest (e.g., business-analytics, machine-learning): ").lower().strip()
    courses = input("Enter the courses (comma-separated): ").split(",")
    
    # Format the new rule
    course_asserts = "\n    ".join([f'(assert (recommend "{course.strip()}"))' for course in courses])
    new_rule = f"""
    (defrule {rule_name}
        (major {major})
        (interest {interest})
        =>
        {course_asserts}
    )
    """
    # Add the new rule to CLIPS
    try:
        env.build(new_rule)
        print("New rule added successfully!")
    except clips.CLIPSError as e:
        print(f"Error adding rule: {e}")

def delete_rule():
    print("Deleting a rule.")
    rule_name = input("Enter the name of the rule to delete: ").strip()
    try:
        rule = env.find_rule(rule_name)
        rule.retract()
        print(f"Rule '{rule_name}' deleted successfully!")
    except clips.CLIPSError:
        print(f"Rule '{rule_name}' not found.")

def view_rules():
    print("\nCurrent Rules in the System:")
    for rule in env.rules():
        print(f"- {rule.name}")

def edit_rule():
    print("Editing a rule.")
    old_rule_name = input("Enter the name of the rule to edit: ").strip()
    try:
        rule = env.find_rule(old_rule_name)
        rule.retract()
    except clips.CLIPSError:
        print(f"Rule '{old_rule_name}' not found.")
        return
    
    # Add the updated rule
    print("Now, define the updated rule:")
    add_rule()

# User functionality
def user_mode():
    major = input("Enter your major (bia/ai/st/dcn/bio): ").lower()

    # Ask for specific interest within the major
    if major == 'bia':
        interest = input("Do you prefer (business-analytics): ").lower()
    elif major == 'ai':
        interest = input("Do you prefer (machine-learning): ").lower()
    elif major == 'st':
        interest = input("Do you prefer (cybersecurity): ").lower()
    elif major == 'dcn':
        interest = input("Do you prefer (networking): ").lower()
    elif major == 'bio':
        interest = input("Do you prefer (bioinformatics): ").lower()

    # Assert user input into CLIPS
    env.assert_string(f"(major {major})")
    env.assert_string(f"(interest {interest})")

    # Run the inference engine
    env.run()

    # Display recommendations
    print("\nRecommended Courses for Your Major:")
    for fact in env.facts():
        if fact.template.name == "recommend":
            print(f"- {fact[0]}")

# Admin functionality menu
def admin_mode():
    while True:
        print("\nAdmin Menu:")
        print("1. Add a New Rule")
        print("2. Edit an Existing Rule")
        print("3. Delete a Rule")
        print("4. View All Rules")
        print("5. Exit Admin Mode")
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            add_rule()
        elif choice == "2":
            edit_rule()
        elif choice == "3":
            delete_rule()
        elif choice == "4":
            view_rules()
        elif choice == "5":
            print("Exiting admin mode.")
            break
        else:
            print("Invalid choice. Please try again.")

# Main program
def main():
    mode = input("Are you a user or admin? (user/admin): ").lower().strip()
    if mode == "admin":
        admin_mode()
    elif mode == "user":
        user_mode()
    else:
        print("Invalid mode selected. Please try again.")

if _name_ == "_main_":
    main()