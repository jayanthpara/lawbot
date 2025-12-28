"""
Response Generator
Formats the decision into user-friendly terminal output
"""

class ResponseGenerator:
    """Generates formatted responses for terminal display"""
    
    def __init__(self):
        self.width = 60
    
    def generate(self, decision, memory=None, is_followup=False):
        """
        Generate a formatted response from decision data
        
        Args:
            decision: Dict from decision engine
            memory: MemoryManager instance for context
            is_followup: Whether this is a follow-up question
            
        Returns:
            Formatted string for terminal display
        """
        response_parts = []
        
        # For follow-up questions, provide more concise responses
        if is_followup and memory:
            response_parts.append(self._format_followup_response(decision, memory))
        else:
            # Full response for new issues
            # Emergency alert if high urgency
            if decision.get('emergency_response'):
                response_parts.append(self._format_emergency(decision['emergency_response']))
            
            # Acknowledgment and empathy
            response_parts.append(self._format_acknowledgment(
                decision['category'], 
                decision['urgency']
            ))
            
            # Issue identification
            response_parts.append(self._format_identification(decision))
            
            # Applicable laws
            response_parts.append(self._format_laws(decision['laws']))
            
            # Recommended actions
            response_parts.append(self._format_actions(decision['actions']))
            
            # Lawyer recommendation
            response_parts.append(self._format_lawyer(decision['lawyer_type']))
            
            # Helplines
            if decision['helplines']:
                response_parts.append(self._format_helplines(decision['helplines']))
            
            # Additional advice
            if decision.get('additional_advice'):
                response_parts.append(self._format_advice(decision['additional_advice']))
            
            # Disclaimer
            response_parts.append(self._format_disclaimer())
        
        return "\n".join(response_parts)
    
    def _format_emergency(self, emergency):
        """Format emergency response"""
        lines = []
        lines.append("╔" + "═" * (self.width - 2) + "╗")
        lines.append("║" + " " * (self.width - 2) + "║")
        lines.append(self._center_text(emergency['message'], '║'))
        lines.append("║" + " " * (self.width - 2) + "║")
        lines.append("╚" + "═" * (self.width - 2) + "╝")
        lines.append("")
        lines.append("🚨 IMMEDIATE ACTIONS TO TAKE:")
        lines.append("")
        
        for action in emergency['immediate_actions']:
            lines.append(f"   {action}")
        
        lines.append("")
        lines.append("📞 ALL EMERGENCY HELPLINES:")
        for name, number in emergency['all_emergency_helplines'].items():
            lines.append(f"   • {name}: {number}")
        
        lines.append("")
        lines.append("─" * self.width)
        lines.append("")
        
        return "\n".join(lines)
    
    def _format_acknowledgment(self, category, urgency):
        """Format empathetic acknowledgment"""
        urgency_responses = {
            'high': "I understand this is an urgent and difficult situation. Your safety and wellbeing are most important.",
            'medium': "I understand you're going through a difficult situation. Let me help you understand your options.",
            'low': "Thank you for sharing your situation. Let me provide you with relevant information."
        }
        
        empathy = urgency_responses.get(urgency, urgency_responses['low'])
        return f"🤖 {empathy}\n"
    
    def _format_identification(self, decision):
        """Format issue identification"""
        lines = []
        lines.append("📋 ISSUE IDENTIFIED:")
        lines.append(f"   Category: {decision['category_title']}")
        lines.append(f"   Description: {decision['description']}")
        
        if decision.get('matched_keywords'):
            keywords = ', '.join(decision['matched_keywords'][:5])
            lines.append(f"   Keywords matched: {keywords}")
        
        confidence_msg = {
            'high': '✓ High confidence in classification',
            'medium': '~ Medium confidence - may involve multiple areas',
            'low': '? Lower confidence - please provide more details if needed'
        }
        lines.append(f"   {confidence_msg.get(decision['confidence'], '')}")
        lines.append("")
        
        return "\n".join(lines)
    
    def _format_laws(self, laws):
        """Format applicable laws"""
        lines = []
        lines.append("⚖️  APPLICABLE LAWS:")
        for law in laws:
            lines.append(f"   • {law}")
        lines.append("")
        return "\n".join(lines)
    
    def _format_actions(self, actions):
        """Format recommended actions"""
        lines = []
        lines.append("✅ STEPS YOU CAN TAKE:")
        for i, action in enumerate(actions, 1):
            lines.append(f"   {i}. {action}")
        lines.append("")
        return "\n".join(lines)
    
    def _format_lawyer(self, lawyer_type):
        """Format lawyer recommendation"""
        lines = []
        lines.append("👨‍⚖️  LEGAL REPRESENTATION:")
        lines.append(f"   You should consult: {lawyer_type}")
        lines.append("   You can find lawyers through:")
        lines.append("   • Bar Council of your state")
        lines.append("   • Legal Services Authority (free legal aid)")
        lines.append("   • Referrals from trusted sources")
        lines.append("")
        return "\n".join(lines)
    
    def _format_helplines(self, helplines):
        """Format helpline numbers"""
        lines = []
        lines.append("📞 IMPORTANT HELPLINES:")
        for helpline in helplines:
            lines.append(f"   • {helpline}")
        lines.append("")
        return "\n".join(lines)
    
    def _format_advice(self, advice_list):
        """Format additional advice"""
        lines = []
        lines.append("💡 ADDITIONAL GUIDANCE:")
        for advice in advice_list:
            # Wrap long lines
            wrapped = self._wrap_text(advice, self.width - 6)
            for line in wrapped:
                lines.append(f"   • {line}" if line == wrapped[0] else f"     {line}")
        lines.append("")
        return "\n".join(lines)
    
    def _format_disclaimer(self):
        """Format disclaimer"""
        lines = []
        lines.append("⚠️  IMPORTANT DISCLAIMER:")
        lines.append("   This information is for general guidance only and does not")
        lines.append("   constitute legal advice. Laws and procedures may vary based")
        lines.append("   on location and specific circumstances. Please consult a")
        lines.append("   qualified lawyer for advice tailored to your situation.")
        return "\n".join(lines)
    
    def _format_followup_response(self, decision, memory):
        """Format concise response for follow-up questions"""
        lines = []
        lines.append("🤖 Based on your previous context:")
        lines.append(f"   {memory.get_case_summary()}\n")
        
        # Provide targeted information
        if decision.get('actions'):
            lines.append("✅ RELEVANT STEPS:")
            for i, action in enumerate(decision['actions'][:3], 1):
                lines.append(f"   {i}. {action}")
            lines.append("")
        
        if decision.get('additional_advice'):
            lines.append("💡 ADVICE:")
            for advice in decision['additional_advice'][:2]:
                wrapped = self._wrap_text(advice, self.width - 6)
                for line in wrapped:
                    lines.append(f"   {line}")
            lines.append("")
        
        return "\n".join(lines)
    
    def _center_text(self, text, border_char=''):
        """Center text within width"""
        padding = (self.width - len(text) - 2) // 2
        return f"{border_char}{' ' * padding}{text}{' ' * (self.width - len(text) - padding - 2)}{border_char}"
    
    def _wrap_text(self, text, width):
        """Wrap text to specified width"""
        words = text.split()
        lines = []
        current_line = []
        current_length = 0
        
        for word in words:
            if current_length + len(word) + len(current_line) <= width:
                current_line.append(word)
                current_length += len(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
                current_length = len(word)
        
        if current_line:
            lines.append(' '.join(current_line))
        
        return lines if lines else [text]