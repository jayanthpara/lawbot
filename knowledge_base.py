"""
Knowledge Base for Legal Information
Contains laws, procedures, and guidance for different legal issues
"""

KNOWLEDGE_BASE = {
    'domestic_violence': {
        'title': 'Domestic Violence',
        'description': 'Physical, emotional, verbal, economic, or sexual abuse by family members',
        'laws': [
            'Protection of Women from Domestic Violence Act, 2005 (PWDVA)',
            'Section 498A IPC - Cruelty by husband or relatives',
            'Section 304B IPC - Dowry death',
            'Dowry Prohibition Act, 1961'
        ],
        'actions': [
            'File a complaint at the nearest police station immediately',
            'Approach Protection Officer or Magistrate for protection order',
            'Get medical examination done and preserve evidence',
            'Apply for protection, residence, custody, maintenance orders',
            'Contact local NGOs for shelter and support',
            'File FIR under relevant IPC sections'
        ],
        'lawyer_type': 'Family Law Lawyer or Criminal Lawyer specializing in domestic violence cases',
        'helplines': [
            'Women Helpline: 181',
            'National Commission for Women (NCW): 7827-170-170',
            'Police Emergency: 100',
            'Women in Distress: 1091'
        ],
        'urgency_note': 'If you are in immediate danger, call 100 (Police) or 181 (Women Helpline) RIGHT NOW.'
    },
    
    'workplace_harassment': {
        'title': 'Workplace Harassment',
        'description': 'Sexual harassment, discrimination, or unfair treatment at workplace',
        'laws': [
            'Sexual Harassment of Women at Workplace (Prevention, Prohibition and Redressal) Act, 2013 (POSH Act)',
            'Equal Remuneration Act, 1976',
            'Maternity Benefit Act, 1961',
            'Industrial Disputes Act, 1947',
            'Payment of Wages Act, 1936'
        ],
        'actions': [
            'Document all incidents with dates, times, and witnesses',
            'File written complaint with Internal Complaints Committee (ICC)',
            'If no ICC exists, approach Local Complaints Committee (LCC)',
            'Send legal notice to employer if necessary',
            'File complaint with Labour Commissioner',
            'Approach Industrial Tribunal for unfair termination',
            'File police complaint for serious harassment or assault'
        ],
        'lawyer_type': 'Labour Law Lawyer or Employment Law Specialist',
        'helplines': [
            'National Commission for Women: 7827-170-170',
            'Ministry of Labour Helpline: 1800-111-5442',
            'She-Box (Online complaint portal for workplace harassment)'
        ],
        'urgency_note': None
    },
    
    'cyber_crime': {
        'title': 'Cyber Crime',
        'description': 'Online fraud, hacking, identity theft, cyberbullying, or digital harassment',
        'laws': [
            'Information Technology Act, 2000 (especially Sections 66, 66A, 66C, 66D, 67)',
            'Section 354D IPC - Stalking',
            'Section 509 IPC - Insulting modesty of women',
            'Section 420 IPC - Cheating',
            'Section 465-471 IPC - Forgery'
        ],
        'actions': [
            'Take screenshots and preserve all digital evidence',
            'Do NOT delete messages, emails, or posts',
            'File complaint at Cyber Crime Police Station',
            'Report online at www.cybercrime.gov.in',
            'Block the harasser on all platforms',
            'Report to social media platforms',
            'Inform your bank immediately if financial fraud',
            'Change all passwords and enable 2-factor authentication'
        ],
        'lawyer_type': 'Cyber Law Lawyer or Criminal Lawyer with cyber crime expertise',
        'helplines': [
            'Cyber Crime Helpline: 1930',
            'National Cyber Crime Reporting Portal: www.cybercrime.gov.in',
            'Women Cyber Helpline: 7827-170-170'
        ],
        'urgency_note': 'For financial fraud, contact your bank IMMEDIATELY to freeze accounts.'
    },
    
    'family_dispute': {
        'title': 'Family Dispute',
        'description': 'Divorce, child custody, maintenance, property inheritance, or family conflicts',
        'laws': [
            'Hindu Marriage Act, 1955 (for Hindus)',
            'Special Marriage Act, 1954',
            'Muslim Personal Law (Shariat) Application Act, 1937',
            'Indian Divorce Act, 1869 (for Christians)',
            'Hindu Succession Act, 1956',
            'Guardian and Wards Act, 1890',
            'Hindu Adoption and Maintenance Act, 1956',
            'Section 125 CrPC - Maintenance'
        ],
        'actions': [
            'Gather all relevant documents (marriage certificate, property papers, etc.)',
            'Try mediation or family counseling first',
            'Consult a family law lawyer',
            'File petition in Family Court',
            'Apply for interim maintenance if needed',
            'Document all incidents and communications',
            'Consider mutual consent divorce if possible'
        ],
        'lawyer_type': 'Family Law Lawyer',
        'helplines': [
            'Family Court Helpline (varies by city)',
            'Legal Services Authority: 15100',
            'Women Helpline: 181'
        ],
        'urgency_note': None
    },
    
    'financial_fraud': {
        'title': 'Financial Fraud',
        'description': 'Cheating, investment scams, loan fraud, or financial misappropriation',
        'laws': [
            'Section 420 IPC - Cheating',
            'Section 406 IPC - Criminal breach of trust',
            'Section 138 Negotiable Instruments Act - Cheque bounce',
            'Prevention of Money Laundering Act, 2002',
            'Companies Act, 2013',
            'Consumer Protection Act, 2019'
        ],
        'actions': [
            'Collect all documentary evidence (receipts, agreements, communications)',
            'File FIR at Economic Offences Wing or local police station',
            'Send legal notice demanding payment',
            'File civil suit for recovery of money',
            'File complaint with Economic Offences Wing',
            'Report to RBI Banking Ombudsman if bank involved',
            'File case under Section 138 NI Act for cheque bounce',
            'Report investment fraud to SEBI or RBI'
        ],
        'lawyer_type': 'Corporate Lawyer, Criminal Lawyer, or Civil Lawyer specializing in financial matters',
        'helplines': [
            'Economic Offences Wing (contact local)',
            'RBI Ombudsman: 14448',
            'National Consumer Helpline: 1800-11-4000',
            'Cyber Crime (for online fraud): 1930'
        ],
        'urgency_note': None
    },
    
    'property_dispute': {
        'title': 'Property Dispute',
        'description': 'Land disputes, landlord-tenant issues, illegal possession, or real estate fraud',
        'laws': [
            'Transfer of Property Act, 1882',
            'Real Estate (Regulation and Development) Act, 2016 (RERA)',
            'Rent Control Acts (varies by state)',
            'Easements Act, 1882',
            'Specific Relief Act, 1963',
            'Indian Contract Act, 1872'
        ],
        'actions': [
            'Gather all property documents and agreements',
            'Check property records at Sub-Registrar office',
            'Send legal notice to the other party',
            'File civil suit for possession or injunction',
            'File complaint with RERA for builder disputes',
            'Approach Rent Control Authority for tenant issues',
            'Consider mediation before litigation',
            'File police complaint if fraud or criminal trespass'
        ],
        'lawyer_type': 'Property Lawyer or Civil Lawyer',
        'helplines': [
            'RERA Helpline (varies by state)',
            'Consumer Forum: 1800-11-4000',
            'Local Sub-Registrar Office'
        ],
        'urgency_note': None
    },
    
    'consumer_complaint': {
        'title': 'Consumer Complaint',
        'description': 'Defective products, poor services, or unfair trade practices',
        'laws': [
            'Consumer Protection Act, 2019',
            'Sale of Goods Act, 1930',
            'Indian Contract Act, 1872'
        ],
        'actions': [
            'Keep all bills, receipts, and warranty documents',
            'Send written complaint to seller/service provider',
            'File complaint in Consumer Forum (online or offline)',
            'Visit www.consumerhelpline.gov.in',
            'File case in District, State, or National Consumer Forum based on claim value',
            'Gather evidence (photos, videos, witnesses)'
        ],
        'lawyer_type': 'Consumer Law Lawyer (optional - you can file yourself)',
        'helplines': [
            'National Consumer Helpline: 1800-11-4000',
            'Consumer Online Resource & Empowerment (CORE)',
            'www.consumerhelpline.gov.in'
        ],
        'urgency_note': None
    },
    
    'general_legal': {
        'title': 'General Legal Matter',
        'description': 'Legal issue requiring assessment',
        'laws': [
            'Indian Penal Code, 1860',
            'Code of Civil Procedure, 1908',
            'Code of Criminal Procedure, 1973',
            'Indian Evidence Act, 1872'
        ],
        'actions': [
            'Document your issue with dates and details',
            'Gather all relevant evidence and documents',
            'Consult a qualified lawyer for proper assessment',
            'Contact Legal Services Authority for free legal aid if eligible',
            'Visit your local police station if criminal matter',
            'Approach civil court if it\'s a civil dispute'
        ],
        'lawyer_type': 'General Practice Lawyer or specialized lawyer after assessment',
        'helplines': [
            'Legal Services Authority: 15100',
            'Police: 100',
            'District Legal Services Authority (local contact)'
        ],
        'urgency_note': None
    }
}

# Emergency helplines that apply across categories
EMERGENCY_HELPLINES = {
    'Police Emergency': '100',
    'Women Helpline': '181',
    'Child Helpline': '1098',
    'Senior Citizens Helpline': '14567',
    'Legal Services Authority': '15100',
    'Cyber Crime': '1930',
    'Ambulance': '108'
}