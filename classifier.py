"""
Legal Issue Classifier
Uses keyword-based classification to identify legal problem categories
"""

import re

class LegalClassifier:
    """Classifies user input into legal categories"""
    
    def __init__(self):
        # Define keywords for each category
        self.categories = {
            'domestic_violence': {
                'keywords': [
                    'husband', 'wife', 'spouse', 'abuse', 'beaten', 'hit', 'violence',
                    'domestic', 'assault', 'physical', 'torture', 'dowry', 'harassment',
                    'marital', 'threatening', 'beating', 'injured', 'harm', 'hurt',
                    'cruelty', 'acid attack', 'burns'
                ],
                'weight': 1.0
            },
            'workplace_harassment': {
                'keywords': [
                    'workplace', 'office', 'boss', 'manager', 'colleague', 'sexual harassment',
                    'discrimination', 'fired', 'terminated', 'salary', 'wages', 'unpaid',
                    'overtime', 'work', 'employer', 'employee', 'resignation', 'forced',
                    'promotion', 'demotion', 'retaliation', 'maternity', 'leave'
                ],
                'weight': 1.0
            },
            'cyber_crime': {
                'keywords': [
                    'cyber', 'hacked', 'hacking', 'online', 'internet', 'social media',
                    'facebook', 'instagram', 'whatsapp', 'email', 'account', 'password',
                    'phishing', 'scam', 'fraud', 'identity theft', 'fake profile',
                    'morphed', 'photos', 'videos', 'cyberbullying', 'stalking', 'trolling',
                    'upi', 'digital', 'otp', 'bank account', 'transaction'
                ],
                'weight': 1.0
            },
            'family_dispute': {
                'keywords': [
                    'divorce', 'custody', 'child', 'alimony', 'maintenance', 'property',
                    'inheritance', 'will', 'succession', 'family', 'parent', 'father',
                    'mother', 'son', 'daughter', 'siblings', 'partition', 'estate',
                    'guardian', 'adoption', 'marriage', 'separation', 'dowry demand'
                ],
                'weight': 1.0
            },
            'financial_fraud': {
                'keywords': [
                    'fraud', 'cheating', 'scam', 'money', 'loan', 'investment', 'ponzi',
                    'chit fund', 'mlm', 'cheque', 'bounced', 'defaulted', 'debt',
                    'credit card', 'bank', 'financial', 'embezzlement', 'forgery',
                    'fake company', 'scheme', 'promised returns', 'deposit'
                ],
                'weight': 1.0
            },
            'property_dispute': {
                'keywords': [
                    'property', 'land', 'house', 'flat', 'apartment', 'landlord', 'tenant',
                    'rent', 'eviction', 'lease', 'agreement', 'registry', 'illegal construction',
                    'encroachment', 'builder', 'possession', 'security deposit', 'maintenance',
                    'society', 'real estate', 'plot', 'title deed'
                ],
                'weight': 1.0
            },
            'consumer_complaint': {
                'keywords': [
                    'consumer', 'product', 'defective', 'service', 'refund', 'warranty',
                    'replacement', 'deficiency', 'shop', 'merchant', 'seller', 'bought',
                    'purchased', 'damaged', 'faulty', 'complaint', 'company', 'brand'
                ],
                'weight': 1.0
            }
        }
        
        # Urgency indicators
        self.urgency_keywords = {
            'high': [
                'immediate', 'emergency', 'danger', 'life threatening', 'suicide',
                'kill', 'murder', 'dying', 'blood', 'serious injury', 'hospital',
                'tonight', 'right now', 'urgent', 'help me', 'save', 'afraid',
                'scared', 'fear', 'threatening to kill', 'weapon', 'knife', 'gun'
            ],
            'medium': [
                'soon', 'worried', 'concerned', 'harassment', 'repeated', 'continues',
                'everyday', 'daily', 'scared', 'anxious', 'stress', 'cant sleep'
            ]
        }
    
    def classify(self, text, context=None):
        """
        Classify user input into legal categories with context awareness
        Returns dict with category scores
        
        Args:
            text: Current user input
            context: Optional context from memory manager
        """
        text_lower = text.lower()
        
        # If context exists and has issue type, boost that category
        context_category = None
        if context and context.get('issue_type'):
            context_category = context['issue_type']
        
        scores = {}
        
        # Calculate score for each category
        for category, data in self.categories.items():
            score = 0
            matches = []
            
            for keyword in data['keywords']:
                if keyword in text_lower:
                    score += data['weight']
                    matches.append(keyword)
            
            # Boost score if this is the context category
            if context_category and category == context_category:
                score += 2  # Context boost
            
            if score > 0:
                scores[category] = {
                    'score': score,
                    'matches': matches
                }
        
        # Return sorted results
        if not scores:
            return {
                'primary_category': 'general_legal',
                'confidence': 'low',
                'all_matches': {}
            }
        
        sorted_categories = sorted(scores.items(), key=lambda x: x[1]['score'], reverse=True)
        primary = sorted_categories[0]
        
        # Determine confidence
        if primary[1]['score'] >= 3:
            confidence = 'high'
        elif primary[1]['score'] >= 2:
            confidence = 'medium'
        else:
            confidence = 'low'
        
        return {
            'primary_category': primary[0],
            'confidence': confidence,
            'score': primary[1]['score'],
            'matches': primary[1]['matches'],
            'all_matches': scores
        }
    
    def check_urgency(self, text):
        """
        Check if the situation is urgent
        Returns urgency level: 'high', 'medium', 'low'
        """
        text_lower = text.lower()
        
        # Check high urgency
        for keyword in self.urgency_keywords['high']:
            if keyword in text_lower:
                return {
                    'level': 'high',
                    'reason': 'Immediate danger or emergency situation detected'
                }
        
        # Check medium urgency
        for keyword in self.urgency_keywords['medium']:
            if keyword in text_lower:
                return {
                    'level': 'medium',
                    'reason': 'Ongoing situation requiring prompt attention'
                }
        
        return {
            'level': 'low',
            'reason': 'Standard legal matter'
        }