"""
Legal Assistance Chatbot - Main Entry Point
Terminal-based chatbot for basic legal guidance in India
Enhanced with memory, session management, and advanced features
"""

import sys
import os
from datetime import datetime
from classifier import LegalClassifier
from decision_engine import DecisionEngine
from response_generator import ResponseGenerator
from memory_manager import MemoryManager
from session_manager import SessionManager
from utils import clear_screen, print_colored, save_conversation

def print_banner():
    """Display welcome banner"""
    banner = """
╔════════════════════════════════════════════════════════════╗
║          LEGAL ASSISTANCE CHATBOT - INDIA v2.0             ║
║                                                            ║
║  🔹 Smart legal guidance with memory & context             ║
║  🔹 Multi-session support & conversation history           ║
║  🔹 Document generation & export                           ║
╚════════════════════════════════════════════════════════════╝

⚠️  DISCLAIMER: This chatbot provides general information only.
    It is NOT a substitute for professional legal advice.
    For specific legal matters, consult a qualified lawyer.

📋 Available Categories:
   • Domestic Violence        • Workplace Harassment
   • Cyber Crime             • Family Disputes
   • Financial Fraud         • Property Issues
   • Consumer Complaints

🎯 New Features:
   • Memory: Remembers context across messages
   • Sessions: Save and resume conversations
   • Export: Generate reports and summaries
   • Follow-ups: Ask related questions
"""
    print_colored(banner, 'cyan')
    print("\n💡 Commands:")
    print("   'help' - Show all commands")
    print("   'exit' - End conversation")
    print("   'save' - Save current session")
    print("   'history' - View conversation history")
    print("   'summary' - Get conversation summary")
    print("   'clear' - Clear screen")
    print("   'memory' - View stored context\n")

def print_help():
    """Display comprehensive help"""
    help_text = """
╔════════════════════════════════════════════════════════════╗
║                    COMMAND REFERENCE                        ║
╚════════════════════════════════════════════════════════════╝

📝 CONVERSATION COMMANDS:
   help              Show this help menu
   exit/quit/bye     End the conversation
   clear             Clear the screen
   
💾 SESSION MANAGEMENT:
   save              Save current conversation to file
   history           View full conversation history
   summary           Get AI-generated summary of conversation
   export            Export conversation as formatted document
   
🧠 MEMORY COMMANDS:
   memory            View what the bot remembers about your case
   forget            Clear specific details from memory
   reset             Reset entire conversation (fresh start)
   
📊 ANALYSIS COMMANDS:
   analyze           Get detailed analysis of your situation
   timeline          View timeline of events mentioned
   evidence          List evidence/documents you should gather
   
🔍 FOLLOW-UP COMMANDS:
   more              Get more details about last topic
   clarify [topic]   Ask for clarification on specific topic
   next              What should I do next?
   
📄 DOCUMENT GENERATION:
   generate fir      Generate FIR draft
   generate notice   Generate legal notice draft
   generate complaint Generate complaint draft
   
🔗 REFERENCE COMMANDS:
   laws              List all applicable laws mentioned
   helplines         Show all relevant helplines
   lawyers           Get detailed lawyer recommendations
   
HOW TO USE:
1. Describe your situation naturally
2. Bot remembers context - you can refer to previous details
3. Ask follow-up questions without repeating yourself
4. Use commands to manage your conversation
5. Save important sessions for future reference

EXAMPLES:
   "My boss has been sexually harassing me for 3 months"
   "What evidence do I need?" (bot remembers harassment context)
   "Can I file a case?" (continues same context)
   save (saves the entire conversation)
"""
    print_colored(help_text, 'yellow')

def handle_command(command, session, memory, response_gen):
    """Handle special commands"""
    cmd = command.lower().strip()
    
    if cmd in ['help', '?', 'commands']:
        print_help()
        return True
    
    elif cmd == 'clear':
        clear_screen()
        print_banner()
        return True
    
    elif cmd == 'history':
        print_colored("\n📜 CONVERSATION HISTORY:\n", 'cyan')
        history = session.get_history()
        for i, msg in enumerate(history, 1):
            role = msg['role'].upper()
            timestamp = msg['timestamp'].strftime('%H:%M:%S')
            print(f"[{timestamp}] {role}: {msg['content'][:100]}...")
        print()
        return True
    
    elif cmd == 'memory':
        print_colored("\n🧠 STORED MEMORY:\n", 'cyan')
        mem_summary = memory.get_summary()
        if mem_summary:
            print(mem_summary)
        else:
            print("No context stored yet. Start describing your situation!")
        print()
        return True
    
    elif cmd == 'summary':
        print_colored("\n📊 CONVERSATION SUMMARY:\n", 'cyan')
        summary = session.generate_summary()
        print(summary)
        print()
        return True
    
    elif cmd == 'save':
        filename = save_conversation(session, memory)
        print_colored(f"\n✅ Conversation saved to: {filename}\n", 'green')
        return True
    
    elif cmd == 'export':
        filename = session.export_to_file()
        print_colored(f"\n✅ Report exported to: {filename}\n", 'green')
        return True
    
    elif cmd == 'reset':
        confirm = input("⚠️  Reset entire conversation? (yes/no): ")
        if confirm.lower() in ['yes', 'y']:
            session.reset()
            memory.reset()
            print_colored("\n✅ Conversation reset. Starting fresh!\n", 'green')
        return True
    
    elif cmd == 'laws':
        print_colored("\n⚖️  APPLICABLE LAWS:\n", 'cyan')
        laws = memory.get_mentioned_laws()
        if laws:
            for law in laws:
                print(f"   • {law}")
        else:
            print("   No laws discussed yet.")
        print()
        return True
    
    elif cmd == 'helplines':
        print_colored("\n📞 RELEVANT HELPLINES:\n", 'cyan')
        helplines = memory.get_helplines()
        if helplines:
            for helpline in helplines:
                print(f"   • {helpline}")
        else:
            print("   No helplines provided yet.")
        print()
        return True
    
    elif cmd == 'timeline':
        print_colored("\n📅 TIMELINE OF EVENTS:\n", 'cyan')
        timeline = memory.get_timeline()
        if timeline:
            for event in timeline:
                print(f"   {event}")
        else:
            print("   No timeline data yet. Mention dates/times in your description.")
        print()
        return True
    
    elif cmd == 'evidence':
        print_colored("\n📋 EVIDENCE CHECKLIST:\n", 'cyan')
        evidence = memory.get_evidence_list()
        if evidence:
            for item in evidence:
                print(f"   ☐ {item}")
        else:
            print("   No evidence list generated yet.")
        print()
        return True
    
    elif cmd == 'next':
        print_colored("\n➡️  NEXT STEPS:\n", 'cyan')
        next_steps = memory.get_next_steps()
        if next_steps:
            for i, step in enumerate(next_steps, 1):
                print(f"   {i}. {step}")
        else:
            print("   Describe your situation first to get personalized next steps.")
        print()
        return True
    
    elif cmd.startswith('generate'):
        doc_type = cmd.replace('generate', '').strip()
        print_colored(f"\n📄 Generating {doc_type.upper()} draft...\n", 'cyan')
        document = session.generate_document(doc_type, memory)
        print(document)
        
        save_doc = input("\n💾 Save this document? (yes/no): ")
        if save_doc.lower() in ['yes', 'y']:
            filename = f"{doc_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(document)
            print_colored(f"✅ Document saved as: {filename}\n", 'green')
        return True
    
    return False

def main():
    """Enhanced main chatbot loop with memory and sessions"""
    clear_screen()
    print_banner()
    
    # Initialize components
    classifier = LegalClassifier()
    decision_engine = DecisionEngine()
    response_gen = ResponseGenerator()
    memory = MemoryManager()
    session = SessionManager()
    
    print_colored("\n🤖 Bot: Hello! I'm your legal assistance bot with memory.", 'green')
    print("     I can remember our conversation and provide contextual help.")
    print("     Tell me what's troubling you, and I'll guide you step by step.\n")
    
    while True:
        try:
            # Get user input
            user_input = input("👤 You: ").strip()
            
            if not user_input:
                continue
            
            # Check for exit commands
            if user_input.lower() in ['exit', 'quit', 'bye', 'goodbye']:
                print_colored("\n🤖 Bot: Before you go...", 'yellow')
                save_prompt = input("     Would you like to save this conversation? (yes/no): ")
                if save_prompt.lower() in ['yes', 'y']:
                    filename = save_conversation(session, memory)
                    print_colored(f"     ✅ Saved to: {filename}", 'green')
                
                print_colored("\n     Thank you for using Legal Assistance Chatbot.", 'cyan')
                print_colored("     Remember: Consult a qualified lawyer for specific advice.", 'cyan')
                print_colored("     Take care and stay safe! 👋\n", 'cyan')
                break
            
            # Handle special commands
            if handle_command(user_input, session, memory, response_gen):
                continue
            
            # Store in session
            session.add_message('user', user_input)
            
            # Update memory with context
            memory.add_context(user_input)
            
            # Process with context
            print_colored("\n🤖 Bot: Analyzing your situation with previous context...\n", 'blue')
            
            # Get context-aware classification
            context = memory.get_full_context()
            classification = classifier.classify(user_input, context)
            urgency = classifier.check_urgency(user_input)
            
            # Check if this is a follow-up question
            is_followup = memory.is_followup_question(user_input)
            
            # Get decision with memory context
            decision = decision_engine.process(
                classification, 
                urgency, 
                user_input,
                memory.get_case_summary()
            )
            
            # Update memory with decision
            memory.update_from_decision(decision)
            
            # Generate context-aware response
            response = response_gen.generate(decision, memory, is_followup)
            
            # Display response
            print(response)
            
            # Store bot response
            session.add_message('assistant', response)
            
            # Suggest follow-up actions
            if not is_followup:
                suggestions = memory.get_suggestions()
                if suggestions:
                    print_colored("\n💡 You might want to ask:", 'yellow')
                    for suggestion in suggestions[:3]:
                        print(f"   • {suggestion}")
            
            print("\n" + "="*60 + "\n")
            
        except KeyboardInterrupt:
            print_colored("\n\n🤖 Bot: Session interrupted.", 'red')
            save_prompt = input("     Save conversation before exit? (yes/no): ")
            if save_prompt.lower() in ['yes', 'y']:
                filename = save_conversation(session, memory)
                print_colored(f"     ✅ Saved to: {filename}", 'green')
            sys.exit(0)
            
        except Exception as e:
            print_colored(f"\n⚠️  Error: An unexpected error occurred.", 'red')
            print(f"     Technical details: {str(e)}")
            print("     Please try again or use 'reset' to start fresh.\n")

if __name__ == "__main__":
    main()