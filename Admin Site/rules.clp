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
)