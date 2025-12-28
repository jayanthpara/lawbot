"""
Memory Manager
Handles conversation context, case details, and long-term memory
"""

import re
from datetime import datetime
from collections import defaultdict

class MemoryManager:
    """Manages conversation memory and context"""
    
    def __init__(self):
        self.short_term = []  # Recent messages for context
        self.long_term = {    # Persistent case information
            'issue_type': None,
            'urgency': None,
            'people_involved': [],
            'locations': [],
            'dates': [],
            'amounts': [],
            'documents_mentioned': [],
            'laws_discussed': [],
            'helplines_provided': [],
            'actions_suggested': [],
            'evidence_needed': []
        }
        self.entities = defaultdict(list)  # Named entities
        self.keywords = set()  # Important keywords
        self.timeline = []  # Chronological events
        self.case_summary = ""
        self.last_category = None
        self.question_history = []
        
    def add_context(self, user_input):
        """Add user input to memory and extract entities"""
        # Add to short-term memory (keep last 10 messages)
        self.short_term.append({
            'content': user_input,
            'timestamp': datetime.now()
        })
        if len(self.short_term) > 10:
            self.short_term.pop(0)
        
        # Extract entities
        self._extract_entities(user_input)
        
        # Extract timeline events
        self._extract_timeline(user_input)
        
        # Store question
        if self._is_question(user_input):
            self.question_history.append(user_input)
    
    def _extract_entities(self, text):
        """Extract named entities from text"""
        # Extract dates
        date_patterns = [
            r'\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b',  # DD/MM/YYYY
            r'\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]* \d{1,2},? \d{4}\b',
            r'\b\d{1,2} (?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]* \d{4}\b',
            r'\b(?:yesterday|today|last week|last month|last year)\b'
        ]
        for pattern in date_patterns:
            matches = re.findall(pattern, text.lower())
            self.long_term['dates'].extend(matches)
        
        # Extract amounts
        amount_pattern = r'(?:rs\.?|₹|inr)\s*\d+(?:,\d{3})*(?:\.\d{2})?'
        amounts = re.findall(amount_pattern, text.lower())
        self.long_term['amounts'].extend(amounts)
        
        # Extract potential names (capitalized words, basic pattern)
        name_pattern = r'\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)*\b'
        names = re.findall(name_pattern, text)
        # Filter out common non-names
        common_words = {'I', 'The', 'My', 'He', 'She', 'They', 'We', 'This', 'That'}
        names = [n for n in names if n not in common_words]
        self.long_term['people_involved'].extend(names)
        
        # Extract locations (basic - cities/states)
        location_keywords = ['in', 'at', 'from', 'to', 'near']
        words = text.split()
        for i, word in enumerate(words):
            if word.lower() in location_keywords and i + 1 < len(words):
                if words[i+1][0].isupper():
                    self.long_term['locations'].append(words[i+1])
        
        # Extract document mentions
        doc_keywords = ['certificate', 'receipt', 'agreement', 'contract', 'email', 
                       'message', 'photo', 'screenshot', 'video', 'evidence', 
                       'document', 'proof', 'record', 'bill', 'invoice']
        for keyword in doc_keywords:
            if keyword in text.lower():
                self.long_term['documents_mentioned'].append(keyword)
    
    def _extract_timeline(self, text):
        """Extract temporal events"""
        temporal_markers = [
            'yesterday', 'today', 'last week', 'last month', 'last year',
            'ago', 'since', 'for', 'started', 'began', 'happened', 'occurred'
        ]
        
        for marker in temporal_markers:
            if marker in text.lower():
                # Find the sentence containing the marker
                sentences = text.split('.')
                for sentence in sentences:
                    if marker in sentence.lower():
                        self.timeline.append({
                            'event': sentence.strip(),
                            'timestamp': datetime.now()
                        })
                        break
    
    def _is_question(self, text):
        """Check if text is a question"""
        question_words = ['what', 'when', 'where', 'who', 'why', 'how', 'can', 'should', 'is', 'do', 'does']
        text_lower = text.lower()
        return text.endswith('?') or any(text_lower.startswith(qw) for qw in question_words)
    
    def is_followup_question(self, text):
        """Determine if this is a follow-up question"""
        followup_indicators = [
            'what about', 'how about', 'what if', 'can i also', 'should i also',
            'what next', 'and then', 'after that', 'what else', 'more details',
            'tell me more', 'explain', 'clarify', 'can you', 'more about'
        ]
        text_lower = text.lower()
        return any(indicator in text_lower for indicator in followup_indicators)
    
    def update_from_decision(self, decision):
        """Update memory from decision engine output"""
        if decision.get('category'):
            self.last_category = decision['category']
            self.long_term['issue_type'] = decision['category']
        
        if decision.get('urgency'):
            self.long_term['urgency'] = decision['urgency']
        
        if decision.get('laws'):
            self.long_term['laws_discussed'].extend(decision['laws'])
        
        if decision.get('helplines'):
            self.long_term['helplines_provided'].extend(decision['helplines'])
        
        if decision.get('actions'):
            self.long_term['actions_suggested'].extend(decision['actions'])
        
        # Build case summary
        self._build_case_summary()
    
    def _build_case_summary(self):
        """Build a comprehensive case summary"""
        parts = []
        
        if self.long_term['issue_type']:
            parts.append(f"Issue Type: {self.long_term['issue_type']}")
        
        if self.long_term['urgency']:
            parts.append(f"Urgency: {self.long_term['urgency']}")
        
        if self.long_term['people_involved']:
            unique_people = list(set(self.long_term['people_involved']))[:5]
            parts.append(f"People Involved: {', '.join(unique_people)}")
        
        if self.long_term['dates']:
            unique_dates = list(set(self.long_term['dates']))[:3]
            parts.append(f"Key Dates: {', '.join(unique_dates)}")
        
        if self.timeline:
            parts.append(f"Events Mentioned: {len(self.timeline)}")
        
        self.case_summary = " | ".join(parts)
    
    def get_full_context(self):
        """Get complete context for classification"""
        context = {
            'recent_messages': [msg['content'] for msg in self.short_term],
            'issue_type': self.long_term['issue_type'],
            'urgency': self.long_term['urgency'],
            'case_summary': self.case_summary
        }
        return context
    
    def get_case_summary(self):
        """Get formatted case summary"""
        return self.case_summary
    
    def get_summary(self):
        """Get human-readable memory summary"""
        lines = []
        
        if self.long_term['issue_type']:
            lines.append(f"📋 Issue Type: {self.long_term['issue_type']}")
        
        if self.long_term['urgency']:
            lines.append(f"⚠️  Urgency Level: {self.long_term['urgency']}")
        
        if self.long_term['people_involved']:
            unique = list(set(self.long_term['people_involved']))[:5]
            lines.append(f"👥 People Mentioned: {', '.join(unique)}")
        
        if self.long_term['dates']:
            unique = list(set(self.long_term['dates']))[:5]
            lines.append(f"📅 Dates: {', '.join(unique)}")
        
        if self.long_term['amounts']:
            unique = list(set(self.long_term['amounts']))[:5]
            lines.append(f"💰 Amounts: {', '.join(unique)}")
        
        if self.long_term['locations']:
            unique = list(set(self.long_term['locations']))[:5]
            lines.append(f"📍 Locations: {', '.join(unique)}")
        
        if self.long_term['documents_mentioned']:
            unique = list(set(self.long_term['documents_mentioned']))[:5]
            lines.append(f"📄 Documents: {', '.join(unique)}")
        
        if self.timeline:
            lines.append(f"📊 Timeline Events: {len(self.timeline)}")
        
        return "\n".join(lines) if lines else "No context stored yet."
    
    def get_mentioned_laws(self):
        """Get list of laws discussed"""
        return list(set(self.long_term['laws_discussed']))
    
    def get_helplines(self):
        """Get list of helplines provided"""
        return list(set(self.long_term['helplines_provided']))
    
    def get_timeline(self):
        """Get formatted timeline"""
        if not self.timeline:
            return []
        return [f"• {event['event']}" for event in self.timeline]
    
    def get_evidence_list(self):
        """Generate evidence checklist based on case"""
        evidence = []
        
        if self.long_term['issue_type'] == 'domestic_violence':
            evidence = [
                'Medical reports and injury photographs',
                'Police complaint/FIR copy',
                'Witness statements',
                'SMS/WhatsApp messages as evidence',
                'Audio/video recordings (if any)',
                'Previous complaint records'
            ]
        elif self.long_term['issue_type'] == 'cyber_crime':
            evidence = [
                'Screenshots of all communications',
                'Email headers and full messages',
                'Transaction records',
                'Bank statements',
                'Account access logs',
                'IP address records (if available)'
            ]
        elif self.long_term['issue_type'] == 'workplace_harassment':
            evidence = [
                'Email exchanges',
                'Written complaints to management',
                'Witness testimonies',
                'Employment contract',
                'Performance reviews',
                'Any written communication'
            ]
        elif self.long_term['issue_type'] == 'financial_fraud':
            evidence = [
                'Signed agreements/contracts',
                'Payment receipts and cheques',
                'Bank statements',
                'Email and SMS communications',
                'Witness statements',
                'Company registration documents'
            ]
        else:
            evidence = [
                'All relevant documents',
                'Photographs and videos',
                'Written communications',
                'Witness contact information',
                'Financial records',
                'Government-issued IDs'
            ]
        
        return evidence
    
    def get_next_steps(self):
        """Get next steps based on current state"""
        if not self.long_term['issue_type']:
            return ["Describe your legal issue in detail"]
        
        steps = []
        if not self.long_term['documents_mentioned']:
            steps.append("Gather all relevant documents and evidence")
        
        if self.long_term['urgency'] == 'high':
            steps.append("Contact emergency helplines immediately")
            steps.append("Ensure your immediate safety")
        
        steps.extend([
            "Consult with a specialized lawyer",
            "File formal complaint/case",
            "Preserve all evidence",
            "Document everything going forward"
        ])
        
        return steps[:5]
    
    def get_suggestions(self):
        """Get suggested follow-up questions"""
        suggestions = []
        
        if self.long_term['issue_type']:
            suggestions.extend([
                "What evidence do I need to collect?",
                "What are the next steps I should take?",
                "How long does this legal process take?"
            ])
        
        if self.long_term['laws_discussed']:
            suggestions.append("Can you explain these laws in simpler terms?")
        
        if self.long_term['urgency'] == 'high':
            suggestions.append("What should I do right now for my safety?")
        
        return suggestions[:5]
    
    def reset(self):
        """Reset all memory"""
        self.__init__()