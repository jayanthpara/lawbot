"""
Session Manager
Handles conversation sessions, history, and persistence
"""

import json
from datetime import datetime
from pathlib import Path

class SessionManager:
    """Manages conversation sessions and history"""
    
    def __init__(self):
        self.session_id = datetime.now().strftime('%Y%m%d_%H%M%S')
        self.messages = []
        self.start_time = datetime.now()
        self.metadata = {
            'session_id': self.session_id,
            'start_time': self.start_time.isoformat(),
            'platform': 'terminal',
            'version': '2.0'
        }
        
        # Create sessions directory if it doesn't exist
        self.sessions_dir = Path('sessions')
        self.sessions_dir.mkdir(exist_ok=True)
    
    def add_message(self, role, content):
        """Add a message to the session"""
        message = {
            'role': role,  # 'user' or 'assistant'
            'content': content,
            'timestamp': datetime.now()
        }
        self.messages.append(message)
    
    def get_history(self):
        """Get full conversation history"""
        return self.messages
    
    def get_recent_messages(self, n=5):
        """Get last n messages"""
        return self.messages[-n:] if len(self.messages) > n else self.messages
    
    def save_session(self, filename=None):
        """Save session to JSON file"""
        if filename is None:
            filename = self.sessions_dir / f"session_{self.session_id}.json"
        
        # Convert datetime objects to strings for JSON
        messages_serializable = []
        for msg in self.messages:
            messages_serializable.append({
                'role': msg['role'],
                'content': msg['content'],
                'timestamp': msg['timestamp'].isoformat()
            })
        
        session_data = {
            'metadata': self.metadata,
            'messages': messages_serializable,
            'message_count': len(self.messages),
            'duration': str(datetime.now() - self.start_time)
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(session_data, f, indent=2, ensure_ascii=False)
        
        return str(filename)
    
    def load_session(self, filename):
        """Load session from JSON file"""
        with open(filename, 'r', encoding='utf-8') as f:
            session_data = json.load(f)
        
        self.metadata = session_data['metadata']
        self.session_id = session_data['metadata']['session_id']
        
        # Convert string timestamps back to datetime
        self.messages = []
        for msg in session_data['messages']:
            self.messages.append({
                'role': msg['role'],
                'content': msg['content'],
                'timestamp': datetime.fromisoformat(msg['timestamp'])
            })
    
    def generate_summary(self):
        """Generate a summary of the conversation"""
        if not self.messages:
            return "No conversation yet."
        
        user_messages = [m for m in self.messages if m['role'] == 'user']
        bot_messages = [m for m in self.messages if m['role'] == 'assistant']
        
        duration = datetime.now() - self.start_time
        
        summary = f"""
╔════════════════════════════════════════════════════════════╗
║                   CONVERSATION SUMMARY                      ║
╚════════════════════════════════════════════════════════════╝

Session ID: {self.session_id}
Started: {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}
Duration: {duration}
Total Messages: {len(self.messages)}
User Messages: {len(user_messages)}
Bot Responses: {len(bot_messages)}

📝 CONVERSATION FLOW:
"""
        
        # Add first user message (the main issue)
        if user_messages:
            first_msg = user_messages[0]['content']
            summary += f"\nInitial Issue:\n   {first_msg[:200]}...\n"
        
        # Add follow-up questions
        if len(user_messages) > 1:
            summary += f"\nFollow-up Questions ({len(user_messages)-1}):\n"
            for msg in user_messages[1:4]:  # Show up to 3 follow-ups
                summary += f"   • {msg['content'][:100]}...\n"
        
        summary += f"\n💡 SESSION STATUS: Active conversation with context maintained\n"
        
        return summary
    
    def export_to_file(self):
        """Export conversation as formatted text document"""
        filename = self.sessions_dir / f"report_{self.session_id}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("LEGAL ASSISTANCE CHATBOT - CONVERSATION REPORT\n")
            f.write("="*70 + "\n\n")
            
            f.write(f"Session ID: {self.session_id}\n")
            f.write(f"Date: {self.start_time.strftime('%Y-%m-%d')}\n")
            f.write(f"Time: {self.start_time.strftime('%H:%M:%S')}\n")
            f.write(f"Duration: {datetime.now() - self.start_time}\n")
            f.write(f"Total Messages: {len(self.messages)}\n\n")
            
            f.write("="*70 + "\n")
            f.write("CONVERSATION TRANSCRIPT\n")
            f.write("="*70 + "\n\n")
            
            for msg in self.messages:
                timestamp = msg['timestamp'].strftime('%H:%M:%S')
                role = "USER" if msg['role'] == 'user' else "BOT"
                f.write(f"[{timestamp}] {role}:\n")
                f.write(f"{msg['content']}\n\n")
                f.write("-"*70 + "\n\n")
            
            f.write("\n" + "="*70 + "\n")
            f.write("DISCLAIMER\n")
            f.write("="*70 + "\n")
            f.write("This conversation transcript is for reference purposes only.\n")
            f.write("The information provided is general guidance and does NOT\n")
            f.write("constitute legal advice. Please consult a qualified lawyer\n")
            f.write("for advice specific to your situation.\n")
        
        return str(filename)
    
    def generate_document(self, doc_type, memory):
        """Generate legal documents based on conversation"""
        case_summary = memory.get_case_summary()
        
        if doc_type in ['fir', 'complaint']:
            return self._generate_fir_draft(memory)
        elif doc_type == 'notice':
            return self._generate_notice_draft(memory)
        else:
            return f"Document type '{doc_type}' is not yet supported.\nAvailable: fir, notice, complaint"
    
    def _generate_fir_draft(self, memory):
        """Generate FIR/Complaint draft"""
        doc = """
╔════════════════════════════════════════════════════════════╗
║               FIRST INFORMATION REPORT (FIR)                ║
║                         DRAFT                               ║
╚════════════════════════════════════════════════════════════╝

[This is a draft template. Fill in the bracketed sections.]

To,
The Station House Officer,
[Police Station Name],
[City, State, PIN]

Subject: Complaint regarding [Brief description of offense]

Respected Sir/Madam,

I, [Your Full Name], son/daughter/wife of [Father's/Husband's Name], 
aged [Age] years, resident of [Full Address with PIN], hereby lodge 
a complaint about the following incident:

INCIDENT DETAILS:
"""
        
        # Add timeline if available
        timeline = memory.get_timeline()
        if timeline:
            doc += "\nCHRONOLOGY OF EVENTS:\n"
            for event in timeline[:5]:
                doc += f"{event}\n"
        
        # Add people involved
        people = memory.long_term.get('people_involved', [])
        if people:
            doc += f"\nPERSONS INVOLVED:\n"
            for person in list(set(people))[:5]:
                doc += f"• {person}\n"
        
        doc += """
NATURE OF OFFENSE:
[Describe what happened in detail]

EVIDENCE AVAILABLE:
"""
        # Add documents mentioned
        docs = memory.long_term.get('documents_mentioned', [])
        if docs:
            for doc_item in list(set(docs)):
                doc += f"• {doc_item}\n"
        
        doc += """
RELIEF SOUGHT:
• Registration of FIR
• Investigation of the matter
• Appropriate legal action against the accused
• [Any other specific relief]

I hereby declare that the above information is true to the best 
of my knowledge and belief.

Date: [DD/MM/YYYY]
Place: [City]

Signature: _________________
Name: [Your Name]
Contact: [Phone Number]
Email: [Email Address]

ATTACHMENTS:
1. Copy of ID proof
2. Supporting documents (if any)
3. [Other relevant documents]

---
Note: This is a draft. Please review with a lawyer before filing.
"""
        return doc
    
    def _generate_notice_draft(self, memory):
        """Generate legal notice draft"""
        doc = """
╔════════════════════════════════════════════════════════════╗
║                    LEGAL NOTICE DRAFT                       ║
╚════════════════════════════════════════════════════════════╝

[This is a draft template. Consult a lawyer before sending.]

LEGAL NOTICE

To,
[Name of Recipient]
[Address]

Dear Sir/Madam,

SUBJECT: LEGAL NOTICE UNDER [RELEVANT ACT/SECTION]

Under instructions from my client [Your Name], I, [Lawyer Name],
Advocate practicing at [Court Name], do hereby serve you with 
this legal notice on the following grounds:

FACTS OF THE CASE:
"""
        
        # Add case summary
        summary = memory.get_case_summary()
        if summary:
            doc += f"\n{summary}\n"
        
        doc += """
LEGAL GROUNDS:
[State applicable laws and sections]

DEMANDS:
1. [Primary demand]
2. [Secondary demand]
3. Compensation for damages and mental agony
4. [Other demands]

NOTICE:
You are hereby called upon to:
• [Action 1] within 15 days
• [Action 2] within 15 days
• Provide written response to this notice

Failing which, my client shall be constrained to initiate 
appropriate legal proceedings against you at your risk as 
to costs and consequences.

This notice is issued without prejudice to all rights, claims, 
and contentions of my client, all of which are expressly reserved.

Date: [DD/MM/YYYY]
Place: [City]

[Lawyer Name]
Advocate
Enrollment No: [Bar Council Number]
Address: [Law Firm Address]
Contact: [Phone/Email]

On behalf of:
[Your Name]
[Your Address]

---
Note: This is a draft. Must be reviewed and sent by a lawyer.
"""
        return doc
    
    def reset(self):
        """Reset session"""
        self.__init__()