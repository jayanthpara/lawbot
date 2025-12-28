Legal Assistance Chatbot for India
A terminal-based chatbot that helps users identify their legal problems, understand applicable laws, and find appropriate legal help in India.

Features
Keyword-based Classification: Identifies legal issues from user descriptions
Urgency Detection: Recognizes emergency situations and provides immediate guidance
Comprehensive Knowledge Base: Covers 7+ major legal categories
Empathetic Responses: Non-judgmental, supportive communication
Actionable Guidance: Clear steps, applicable laws, and lawyer recommendations
Emergency Support: Immediate helplines for urgent situations
Legal Categories Covered
Domestic Violence - Physical/emotional abuse, dowry harassment
Workplace Harassment - Sexual harassment, discrimination, unfair termination
Cyber Crime - Hacking, online fraud, identity theft, cyberbullying
Family Disputes - Divorce, custody, maintenance, property inheritance
Financial Fraud - Investment scams, cheating, loan fraud
Property Disputes - Land issues, landlord-tenant conflicts
Consumer Complaints - Defective products, poor services
Installation
Prerequisites
Python 3.7 or higher
Setup
Clone or download the project:
bash
git clone <repository-url>
cd lawbot
No external dependencies required! The chatbot uses only Python standard library.
Usage
Running the Chatbot
bash
python main.py
Commands
Type your legal issue in plain language
help or ? - Display usage instructions
exit, quit, bye - End the conversation
Example Interactions
You: My husband is physically abusing me and I'm scared
Bot: [Provides domestic violence guidance, emergency helplines, and immediate actions]

You: Someone hacked my bank account and stole money
Bot: [Provides cyber crime guidance, urges to contact bank, lists relevant laws]

You: I'm being sexually harassed at work by my manager
Bot: [Provides workplace harassment guidance, POSH Act information, ICC procedures]
Project Structure
lawbot/
├── main.py                 # Entry point, conversation loop
├── classifier.py           # Keyword-based classification and urgency detection
├── decision_engine.py      # Processes classification and determines recommendations
├── response_generator.py   # Formats responses for terminal display
├── knowledge_base.py       # Legal information, laws, helplines
└── README.md              # This file
How It Works
User Input: User describes their legal problem
Classification: System identifies relevant legal category using keywords
Urgency Check: Detects if situation requires immediate action
Decision Making: Matches issue to knowledge base, determines recommendations
Response Generation: Formats information into clear, empathetic response
Display: Shows applicable laws, actions, lawyer types, and helplines
Key Components
classifier.py
Keyword matching for 7+ legal categories
Urgency detection (high/medium/low)
Confidence scoring
decision_engine.py
Processes classification results
Retrieves relevant legal information
Generates emergency responses
Provides contextual advice
knowledge_base.py
Indian laws and acts for each category
Step-by-step actions
Lawyer recommendations
Helpline numbers
Emergency contacts
response_generator.py
Formats responses for readability
Empathetic acknowledgment
Clear structure with sections
Terminal-friendly output
Safety Features
Non-judgmental: Safe, supportive language throughout
Clear Disclaimers: Reminds users this is not legal advice
Emergency Prioritization: Immediate helplines for urgent situations
Evidence Preservation: Guidance on documenting incidents
No Harmful Advice: Only legal, ethical recommendations
Important Helplines (India)
Police Emergency: 100
Women Helpline: 181
Cyber Crime: 1930
Legal Services Authority: 15100
Child Helpline: 1098
National Commission for Women: 7827-170-170
Limitations
Provides general information only, not specific legal advice
Cannot replace consultation with a qualified lawyer
Knowledge based on Indian laws (may vary by state)
Keyword-based classification may not catch all nuances
No memory between sessions
Legal Disclaimer
IMPORTANT: This chatbot provides general legal information only. It is NOT a substitute for professional legal advice. For specific legal matters, please consult a qualified lawyer. Laws and procedures may vary based on location and circumstances.

Future Enhancements
Potential improvements:

Machine learning-based classification
Multi-language support (Hindi, Tamil, etc.)
State-specific legal information
Integration with lawyer directories
Document template generation
Voice input support
Chat history and context retention
Contributing
Contributions are welcome! Areas for improvement:

Additional legal categories
More detailed state-specific information
Better keyword dictionaries
Improved urgency detection
Enhanced response templates
License
This project is intended for educational and social good purposes.

Support
If you encounter issues or have suggestions:

Document the problem/suggestion
Include example input that caused the issue
Submit as an issue or pull request
Acknowledgments
Legal information based on Indian Penal Code, various Acts, and public legal resources
Helpline numbers from government sources
Created to provide accessible legal guidance to those in need
Remember: If you're in immediate danger, call emergency services (100) or relevant helplines right away. Your safety comes first.

