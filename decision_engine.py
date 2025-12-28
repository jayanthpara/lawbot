"""
Decision Engine
Processes classification results and determines appropriate recommendations
"""

from knowledge_base import KNOWLEDGE_BASE, EMERGENCY_HELPLINES

class DecisionEngine:
    """Makes decisions based on classification and urgency"""
    
    def __init__(self):
        self.knowledge = KNOWLEDGE_BASE
        self.emergency_helplines = EMERGENCY_HELPLINES
    
    def process(self, classification, urgency, user_input, case_summary=None):
        """
        Process the classification and urgency to create a decision
        
        Args:
            classification: Dict from classifier
            urgency: Dict with urgency level
            user_input: Original user text
            case_summary: Optional case summary from memory
            
        Returns:
            Dict with recommendations and information
        """
        category = classification['primary_category']
        confidence = classification['confidence']
        urgency_level = urgency['level']
        
        # Get knowledge base info for the category
        kb_info = self.knowledge.get(category, self.knowledge['general_legal'])
        
        # Build decision object
        decision = {
            'category': category,
            'category_title': kb_info['title'],
            'description': kb_info['description'],
            'confidence': confidence,
            'urgency': urgency_level,
            'urgency_reason': urgency['reason'],
            'laws': kb_info['laws'],
            'actions': kb_info['actions'],
            'lawyer_type': kb_info['lawyer_type'],
            'helplines': kb_info.get('helplines', []),
            'urgency_note': kb_info.get('urgency_note'),
            'matched_keywords': classification.get('matches', []),
            'case_summary': case_summary or "New case"
        }
        
        # Add emergency response if high urgency
        if urgency_level == 'high':
            decision['emergency_response'] = self._get_emergency_response(category)
        
        # Add additional recommendations based on context
        decision['additional_advice'] = self._get_contextual_advice(
            category, urgency_level, user_input
        )
        
        return decision
    
    def _get_emergency_response(self, category):
        """Generate emergency response for high urgency situations"""
        emergency = {
            'message': '⚠️  EMERGENCY SITUATION DETECTED',
            'immediate_actions': []
        }
        
        if category == 'domestic_violence':
            emergency['immediate_actions'] = [
                '🚨 If you are in immediate danger, CALL 100 (Police) or 181 (Women Helpline) NOW',
                '🏃 Move to a safe place if possible (neighbor, friend, family)',
                '🏥 Get medical attention for injuries immediately',
                '📸 Take photos of injuries and preserve evidence',
                '👮 File FIR at nearest police station',
                '🏠 Contact local NGO or shelter for immediate refuge'
            ]
        elif category == 'cyber_crime':
            emergency['immediate_actions'] = [
                '📞 Call 1930 (Cyber Crime Helpline) immediately',
                '🏦 Contact your bank to freeze accounts if money involved',
                '📱 Take screenshots of all evidence',
                '🔒 Change all passwords immediately',
                '👮 File online complaint at www.cybercrime.gov.in'
            ]
        else:
            emergency['immediate_actions'] = [
                '🚨 Call 100 (Police) for immediate help',
                '🏥 Get medical attention if injured',
                '📸 Preserve all evidence',
                '👮 Go to nearest police station'
            ]
        
        emergency['all_emergency_helplines'] = self.emergency_helplines
        
        return emergency
    
    def _get_contextual_advice(self, category, urgency_level, user_input):
        """Provide contextual advice based on the situation"""
        advice = []
        
        # General advice for all situations
        advice.append("Remember: This is general information. Consult a qualified lawyer for advice specific to your situation.")
        
        # Category-specific advice
        if category == 'domestic_violence':
            advice.append("You have the right to live without violence. Don't hesitate to seek help.")
            advice.append("Protection orders can keep abusers away from you.")
            if 'dowry' in user_input.lower():
                advice.append("Dowry harassment is a criminal offense. Keep all evidence of dowry demands.")
        
        elif category == 'workplace_harassment':
            advice.append("Document everything - emails, messages, dates, and witnesses are important.")
            if 'sexual' in user_input.lower():
                advice.append("Every workplace with 10+ employees must have an Internal Complaints Committee.")
        
        elif category == 'cyber_crime':
            advice.append("Digital evidence is crucial. Take screenshots and don't delete anything.")
            advice.append("Report and block the perpetrator on all platforms.")
            if any(word in user_input.lower() for word in ['bank', 'upi', 'account', 'money']):
                advice.append("For financial fraud, time is critical - contact your bank within 24 hours for best chance of recovery.")
        
        elif category == 'family_dispute':
            advice.append("Consider mediation before going to court - it's faster and less expensive.")
            if 'child' in user_input.lower():
                advice.append("In custody matters, the child's welfare is the primary consideration.")
        
        elif category == 'financial_fraud':
            advice.append("Keep all financial documents, receipts, and communication records safe.")
            advice.append("For investment fraud, report to SEBI. For banking fraud, report to RBI.")
        
        # Urgency-based advice
        if urgency_level == 'high':
            advice.append("⚠️  Your safety is the top priority. Don't delay seeking help.")
        elif urgency_level == 'medium':
            advice.append("This situation needs attention soon. Don't wait too long to take action.")
        
        # Legal aid advice
        advice.append("If you cannot afford a lawyer, contact your District Legal Services Authority (DLSA) for free legal aid at 15100.")
        
        return advice