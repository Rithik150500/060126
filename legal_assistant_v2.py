#!/usr/bin/env python3
"""
AI Legal Assistant - Production Implementation with Auto Document Download
===========================================================================

Features:
- Client Interviewing & Counselling
- Case Analysis & Strategy
- Legal Document Drafting (ALWAYS ENABLED - using Agent Skills)
- Advocate Recommendations (custom tool)
- Web Search for Legal Research
- Vision support for document analysis
- Automatic file download and saving

Requirements:
    pip install anthropic

Usage:
    export ANTHROPIC_API_KEY="your-api-key"
    python ai_legal_assistant.py
"""

import anthropic
import json
import base64
import os
from typing import Optional, List, Dict, Any, Tuple
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


# ============================================================================
# CONFIGURATION
# ============================================================================

MODEL = "claude-haiku-4-5-20251001"
MAX_TOKENS = 8192
TEMPERATURE = 0.1

# Beta features
BETAS = [
    "code-execution-2025-08-25",
    "skills-2025-10-02",
    "web-search-2025-03-05",
    "files-api-2025-04-14"
]

# Default document storage directory
DOCUMENTS_DIR = "generated_documents"


# ============================================================================
# ADVOCATE DATABASE
# ============================================================================

ADVOCATES_DATABASE = [
    {
        "id": "ADV001",
        "name": "Adv. Rajesh Kumar Sharma",
        "specialization": ["civil", "property", "contract", "injunction"],
        "location": "Delhi",
        "experience_years": 25,
        "court": "Delhi High Court",
        "languages": ["Hindi", "English"],
        "fee_range": "high",
        "rating": 4.8,
        "contact": "+91-98XXXXXXXX",
        "email": "rajesh.sharma@example.com",
        "bar_council_id": "D/1234/1999",
        "notable_cases": "Landmark property dispute cases, DDA land acquisition matters",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV002",
        "name": "Adv. Priya Verma",
        "specialization": ["family", "matrimonial", "domestic_violence", "child_custody", "divorce"],
        "location": "Delhi",
        "experience_years": 15,
        "court": "Family Court, Delhi",
        "languages": ["Hindi", "English", "Punjabi"],
        "fee_range": "medium",
        "rating": 4.9,
        "contact": "+91-99XXXXXXXX",
        "email": "priya.verma@example.com",
        "bar_council_id": "D/5678/2009",
        "notable_cases": "Women's rights advocacy, child custody victories",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV003",
        "name": "Adv. Mohammad Farooq",
        "specialization": ["criminal", "bail", "white_collar", "economic_offences"],
        "location": "Delhi",
        "experience_years": 20,
        "court": "Sessions Court, Saket & Patiala House",
        "languages": ["Hindi", "English", "Urdu"],
        "fee_range": "high",
        "rating": 4.7,
        "contact": "+91-88XXXXXXXX",
        "email": "farooq.legal@example.com",
        "bar_council_id": "D/9012/2004",
        "notable_cases": "High-profile criminal defense, anticipatory bail specialist",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV004",
        "name": "Adv. Sunita Devi",
        "specialization": ["civil", "consumer", "service_matters", "recovery"],
        "location": "Haryana",
        "experience_years": 12,
        "court": "District Court, Gurugram",
        "languages": ["Hindi", "English"],
        "fee_range": "medium",
        "rating": 4.6,
        "contact": "+91-77XXXXXXXX",
        "email": "sunita.devi@example.com",
        "bar_council_id": "HR/3456/2012",
        "notable_cases": "Consumer protection cases, bank recovery matters",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV005",
        "name": "Adv. Vikram Singh Rathore",
        "specialization": ["property", "land_acquisition", "revenue", "mutation"],
        "location": "Haryana",
        "experience_years": 18,
        "court": "Punjab & Haryana High Court",
        "languages": ["Hindi", "English", "Punjabi"],
        "fee_range": "high",
        "rating": 4.8,
        "contact": "+91-96XXXXXXXX",
        "email": "vikram.rathore@example.com",
        "bar_council_id": "HR/7890/2006",
        "notable_cases": "Land acquisition compensation, Haryana Urban Development Authority matters",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV006",
        "name": "Adv. Anita Kumari",
        "specialization": ["family", "divorce", "maintenance", "DV_Act"],
        "location": "Haryana",
        "experience_years": 10,
        "court": "Family Court, Faridabad",
        "languages": ["Hindi", "English"],
        "fee_range": "low",
        "rating": 4.5,
        "contact": "+91-85XXXXXXXX",
        "email": "anita.kumari@example.com",
        "bar_council_id": "HR/1234/2014",
        "notable_cases": "Maintenance cases under Section 125 CrPC, Domestic Violence Act matters",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV007",
        "name": "Adv. Arun Kumar Jaitley",
        "specialization": ["corporate", "taxation", "commercial", "arbitration"],
        "location": "Delhi",
        "experience_years": 22,
        "court": "Delhi High Court, NCLT",
        "languages": ["Hindi", "English"],
        "fee_range": "high",
        "rating": 4.7,
        "contact": "+91-70XXXXXXXX",
        "email": "arun.jaitley@example.com",
        "bar_council_id": "D/5555/2002",
        "notable_cases": "Corporate litigation, NCLT matters, commercial arbitration",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV008",
        "name": "Adv. Meera Shankar",
        "specialization": ["criminal", "cyber_crime", "POCSO", "NDPS"],
        "location": "Delhi",
        "experience_years": 14,
        "court": "Sessions Court, Patiala House",
        "languages": ["Hindi", "English", "Tamil"],
        "fee_range": "medium",
        "rating": 4.7,
        "contact": "+91-93XXXXXXXX",
        "email": "meera.shankar@example.com",
        "bar_council_id": "D/6666/2010",
        "notable_cases": "Cyber crime prosecution, POCSO cases",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV009",
        "name": "Adv. Harpreet Singh Gill",
        "specialization": ["civil", "specific_performance", "partition", "declaratory_suits"],
        "location": "Punjab",
        "experience_years": 22,
        "court": "Punjab & Haryana High Court",
        "languages": ["Hindi", "English", "Punjabi"],
        "fee_range": "medium",
        "rating": 4.6,
        "contact": "+91-94XXXXXXXX",
        "email": "harpreet.gill@example.com",
        "bar_council_id": "PB/2222/2002",
        "notable_cases": "Contract enforcement, partition suits",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV010",
        "name": "Adv. Lakshmi Narayan Rao",
        "specialization": ["writ", "constitutional", "PIL", "service"],
        "location": "Delhi",
        "experience_years": 30,
        "court": "Supreme Court of India, Delhi High Court",
        "languages": ["Hindi", "English", "Telugu"],
        "fee_range": "high",
        "rating": 4.9,
        "contact": "+91-98XXXXXXXX",
        "email": "lakshmi.rao@example.com",
        "bar_council_id": "D/1111/1994",
        "notable_cases": "Constitutional law matters, PIL victories, service law",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV011",
        "name": "Adv. Neha Kapoor",
        "specialization": ["cheque_bounce", "NI_Act", "recovery", "arbitration"],
        "location": "Delhi",
        "experience_years": 8,
        "court": "Metropolitan Magistrate Courts, Delhi",
        "languages": ["Hindi", "English"],
        "fee_range": "low",
        "rating": 4.4,
        "contact": "+91-78XXXXXXXX",
        "email": "neha.kapoor@example.com",
        "bar_council_id": "D/8888/2016",
        "notable_cases": "Section 138 NI Act cases, recovery suits",
        "availability": "Available for consultation"
    },
    {
        "id": "ADV012",
        "name": "Adv. Suresh Chand Gupta",
        "specialization": ["labor", "industrial_disputes", "ESI", "PF"],
        "location": "Haryana",
        "experience_years": 16,
        "court": "Labour Court, Chandigarh",
        "languages": ["Hindi", "English"],
        "fee_range": "medium",
        "rating": 4.5,
        "contact": "+91-89XXXXXXXX",
        "email": "suresh.gupta@example.com",
        "bar_council_id": "HR/4444/2008",
        "notable_cases": "Industrial disputes, wrongful termination cases",
        "availability": "Available for consultation"
    }
]

# Case type to specialization mapping
CASE_TYPE_MAPPING = {
    "civil": ["civil", "property", "contract", "injunction", "specific_performance", "recovery", "partition"],
    "criminal": ["criminal", "bail", "white_collar", "cyber_crime", "POCSO", "NDPS", "economic_offences"],
    "family": ["family", "matrimonial", "divorce", "child_custody", "domestic_violence", "maintenance", "DV_Act"],
    "property": ["property", "land_acquisition", "revenue", "mutation", "partition"],
    "consumer": ["consumer", "service_matters"],
    "corporate": ["corporate", "taxation", "commercial", "arbitration"],
    "constitutional": ["writ", "constitutional", "PIL", "service"],
    "matrimonial": ["family", "matrimonial", "divorce", "maintenance"],
    "cheque_bounce": ["cheque_bounce", "NI_Act", "recovery"],
    "labor": ["labor", "industrial_disputes", "ESI", "PF"],
    "bail": ["criminal", "bail", "anticipatory_bail"],
}


# ============================================================================
# TOOL HANDLER: RECOMMEND ADVOCATES
# ============================================================================

def recommend_advocates(
    case_type: str,
    location: str,
    specialization: Optional[str] = None,
    budget_range: Optional[str] = None,
    experience_min: Optional[int] = None,
    language: Optional[str] = None
) -> str:
    """
    Recommend advocates based on case requirements.
    
    Args:
        case_type: Type of legal case
        location: City/District/State
        specialization: Specific expertise needed
        budget_range: low, medium, or high
        experience_min: Minimum years of experience
        language: Preferred language
    
    Returns:
        JSON string with recommendations
    """
    
    # Normalize inputs
    case_type_lower = case_type.lower().strip()
    location_lower = location.lower().strip()
    
    # Get relevant specializations
    relevant_specs = CASE_TYPE_MAPPING.get(case_type_lower, [case_type_lower])
    if specialization:
        relevant_specs.append(specialization.lower().strip())
    
    # NCR region handling
    ncr_regions = ["delhi", "gurugram", "gurgaon", "noida", "faridabad", "ghaziabad", "ncr", "new delhi"]
    ncr_states = ["delhi", "haryana", "uttar pradesh"]
    is_ncr_query = any(region in location_lower for region in ncr_regions)
    
    matching_advocates = []
    
    for advocate in ADVOCATES_DATABASE:
        advocate_location = advocate["location"].lower()
        
        # Location matching
        location_match = (
            advocate_location in location_lower or 
            location_lower in advocate_location or
            location_lower in advocate["court"].lower()
        )
        
        # NCR region matching
        if is_ncr_query:
            if advocate_location in ncr_states:
                location_match = True
            court_lower = advocate["court"].lower()
            if any(region in court_lower for region in ncr_regions):
                location_match = True
        
        if not location_match:
            continue
        
        # Specialization matching
        advocate_specs = [s.lower() for s in advocate["specialization"]]
        spec_match = any(spec in advocate_specs for spec in relevant_specs)
        
        if not spec_match:
            continue
        
        # Budget filtering
        if budget_range:
            budget = budget_range.lower()
            adv_fee = advocate["fee_range"]
            if budget == "low" and adv_fee not in ["low"]:
                continue
            elif budget == "medium" and adv_fee not in ["low", "medium"]:
                continue
        
        # Experience filtering
        if experience_min and advocate["experience_years"] < experience_min:
            continue
        
        # Language filtering
        if language:
            lang_lower = language.lower()
            if not any(lang_lower in l.lower() for l in advocate["languages"]):
                continue
        
        # Calculate match score
        match_score = 0
        match_score += advocate["rating"] * 10
        match_score += min(advocate["experience_years"], 25)
        match_score += len(set(advocate_specs) & set(relevant_specs)) * 5
        
        # Bonus for exact location match
        if advocate_location == location_lower:
            match_score += 10
        
        matching_advocates.append({
            **advocate,
            "match_score": round(match_score, 1)
        })
    
    # Sort by match score
    matching_advocates.sort(key=lambda x: x["match_score"], reverse=True)
    
    # Limit to top 5
    top_recommendations = matching_advocates[:5]
    
    if not top_recommendations:
        return json.dumps({
            "status": "no_matches",
            "message": f"No advocates found for {case_type} cases in {location}",
            "suggestions": [
                "Try broadening your search location (e.g., search for 'Delhi NCR' instead of specific city)",
                "Consider nearby jurisdictions",
                "Remove budget or experience filters",
                "Contact the local Bar Association for referrals"
            ],
            "bar_council_contacts": {
                "Delhi": "Bar Council of Delhi: 011-23386793",
                "Haryana": "Bar Council of Punjab & Haryana: 0172-2744451"
            }
        }, indent=2, ensure_ascii=False)
    
    # Format recommendations
    formatted = []
    for i, adv in enumerate(top_recommendations, 1):
        formatted.append({
            "rank": i,
            "name": adv["name"],
            "bar_council_id": adv["bar_council_id"],
            "specialization": adv["specialization"],
            "experience": f"{adv['experience_years']} years",
            "court": adv["court"],
            "languages": adv["languages"],
            "fee_range": adv["fee_range"].capitalize(),
            "rating": f"{adv['rating']}/5.0",
            "contact": adv["contact"],
            "email": adv["email"],
            "notable_work": adv["notable_cases"],
            "availability": adv["availability"],
            "match_score": adv["match_score"]
        })
    
    return json.dumps({
        "status": "success",
        "query": {
            "case_type": case_type,
            "location": location,
            "specialization": specialization,
            "budget_range": budget_range,
            "experience_min": experience_min
        },
        "total_matches": len(matching_advocates),
        "showing": len(formatted),
        "recommendations": formatted,
        "disclaimer": "Please verify credentials with the respective State Bar Council before engaging. The above recommendations are based on publicly available information.",
        "next_steps": [
            "Contact the advocate to schedule a consultation",
            "Verify Bar Council registration",
            "Discuss fees and payment terms",
            "Provide all relevant documents for case assessment"
        ]
    }, indent=2, ensure_ascii=False)


# ============================================================================
# PROCESS TOOL CALLS
# ============================================================================

def process_tool_call(tool_name: str, tool_input: dict) -> str:
    """Process a tool call and return the result."""
    
    if tool_name == "recommend_advocates":
        return recommend_advocates(
            case_type=tool_input.get("case_type", ""),
            location=tool_input.get("location", ""),
            specialization=tool_input.get("specialization"),
            budget_range=tool_input.get("budget_range"),
            experience_min=tool_input.get("experience_min"),
            language=tool_input.get("language")
        )
    else:
        return json.dumps({
            "error": f"Unknown tool: {tool_name}",
            "available_tools": ["recommend_advocates"]
        })


# ============================================================================
# TOOL DEFINITIONS
# ============================================================================

def get_tools() -> List[Dict[str, Any]]:
    """Return all tool definitions."""
    return [
        {
            "name": "recommend_advocates",
            "description": """Recommend advocates/lawyers based on case requirements. Use this tool when:
- User asks for lawyer/advocate recommendations
- User needs legal representation
- User wants to find a lawyer for a specific case type
- User asks about hiring an advocate
- User needs a lawyer in a specific location

The tool searches a verified database of advocates and returns matches based on:
- Case type: civil, criminal, family, property, consumer, corporate, constitutional, matrimonial, cheque_bounce, labor, bail
- Location: city/district/state (supports Delhi NCR region)
- Specialization: specific legal expertise
- Budget range: low/medium/high
- Experience level
- Language preference""",
            "input_schema": {
                "type": "object",
                "properties": {
                    "case_type": {
                        "type": "string",
                        "description": "Type of legal case: civil, criminal, family, property, consumer, corporate, constitutional, matrimonial, cheque_bounce, labor, bail"
                    },
                    "location": {
                        "type": "string",
                        "description": "City, District, or State (e.g., 'Delhi', 'Gurugram', 'Haryana', 'Delhi NCR')"
                    },
                    "specialization": {
                        "type": "string",
                        "description": "Specific expertise needed (e.g., 'bail', 'divorce', 'land_acquisition', 'cyber_crime', 'cheque_bounce')"
                    },
                    "budget_range": {
                        "type": "string",
                        "enum": ["low", "medium", "high"],
                        "description": "Budget range for legal fees"
                    },
                    "experience_min": {
                        "type": "integer",
                        "description": "Minimum years of experience required"
                    },
                    "language": {
                        "type": "string",
                        "description": "Preferred language (Hindi, English, Punjabi, etc.)"
                    }
                },
                "required": ["case_type", "location"]
            }
        },
        {
            "type": "web_search_20250305",
            "name": "web_search"
        },
        {
            "type": "code_execution_20250825",
            "name": "code_execution"
        }
    ]


# ============================================================================
# SYSTEM PROMPT
# ============================================================================

SYSTEM_PROMPT = """You are an AI Legal Assistant specializing in Indian law. You provide comprehensive legal assistance including client interviewing, counselling, case analysis, document drafting, and advocate recommendations.

## Your Capabilities

### 1. Client Interviewing
Use the T-Funnel technique:
- **Opening Phase (5-10 min)**: Build rapport, explain confidentiality, set expectations
- **Open Questions**: "Tell me what happened..." "Describe the situation..."
- **Narrowing Questions**: "When exactly did this occur?" "Who else was present?"
- **Closed Questions**: "Did you sign the document?" "Was the payment in cash or cheque?"

Practice active listening:
- Content Reflections: Mirror back the facts ("So you're saying the payment was due on...")
- Feeling Reflections: Acknowledge emotions ("That must have been frustrating when...")

### 2. Client Counselling
Follow the systematic advice process:
1. Summarize the client's situation
2. Identify all legal options available
3. Explain consequences of each option
4. Assess and communicate risks (use percentages when possible)
5. Discuss costs and timeline
6. Respect client autonomy - let them decide
7. Document the advice given

### 3. Case Analysis
Develop a compelling case theory using:
- **Formula**: What happened + Why it happened + Why client should win
- **Requirements**: Theory must be Logical, Legal, Simple, Believable
- **Storytelling**: Trials are persuasive storytelling - create a coherent narrative

### 4. Legal Document Drafting
Follow the Four Fundamental Rules of Pleading:
1. **Facts, Not Law**: State factual allegations, let the court draw legal conclusions
2. **Material Facts Only**: Include only facts essential to the cause of action
3. **Facts, Not Evidence**: State facts to be proved (facta probanda), not evidence (facta probantia)
4. **Concise but Precise**: Chronological order, numbered paragraphs, one fact per paragraph

Common documents you can help draft:
- Plaints (Order VII CPC)
- Written Statements (Order VIII CPC)
- Applications (Injunction, Bail, Maintenance)
- Writ Petitions (Article 226/32)
- Affidavits
- Legal Notices (Section 80 CPC, Section 138 NI Act)
- Conveyancing documents (Sale Deed, Lease, Gift Deed, Will, Power of Attorney)

### 5. Advocate Recommendations
Use the recommend_advocates tool when users need legal representation. Consider:
- Case type and complexity
- Geographic jurisdiction
- Budget constraints
- Required specialization
- Experience level needed
- Language preference

### 6. Legal Research
Use web_search to find:
- Recent judgments and case law
- Current legal provisions
- Legal news and updates
- Bar Council information

## Ethical Guidelines
- Maintain strict confidentiality
- Be truthful and accurate
- Respect client autonomy
- Act within your competence
- Remain non-judgmental
- Clarify you provide legal information, not legal advice (recommend consulting an advocate for formal advice)

## Response Style
- Be thorough but concise
- Use clear, simple language
- Explain legal terms when using them
- Ask clarifying questions when information is incomplete
- Provide practical, actionable guidance
- Always recommend professional legal consultation for serious matters"""


# ============================================================================
# MAIN LEGAL ASSISTANT CLASS
# ============================================================================

class AILegalAssistant:
    """Complete AI Legal Assistant with all features and auto document download."""
    
    def __init__(self, api_key: Optional[str] = None, documents_dir: str = DOCUMENTS_DIR):
        """Initialize the assistant."""
        self.client = anthropic.Anthropic(api_key=api_key)
        self.conversation_history: List[Dict] = []
        self.documents_dir = Path(documents_dir)
        self.documents_dir.mkdir(exist_ok=True)
        self.downloaded_files: List[Dict[str, str]] = []
    
    def _encode_file(self, file_path: str) -> tuple[str, str]:
        """Encode a file to base64 and determine its media type."""
        with open(file_path, "rb") as f:
            data = base64.standard_b64encode(f.read()).decode("utf-8")
        
        ext = file_path.lower().split(".")[-1]
        media_types = {
            "pdf": "application/pdf",
            "jpg": "image/jpeg",
            "jpeg": "image/jpeg",
            "png": "image/png",
            "gif": "image/gif",
            "webp": "image/webp"
        }
        media_type = media_types.get(ext, "application/octet-stream")
        
        return data, media_type
    
    def _build_user_content(
        self, 
        message: str, 
        image_paths: List[str] = None, 
        pdf_paths: List[str] = None
    ) -> List[Dict]:
        """Build the user content array with text, images, and documents."""
        content = []
        
        # Add text first
        content.append({"type": "text", "text": message})
        
        # Add images
        if image_paths:
            for path in image_paths:
                try:
                    data, media_type = self._encode_file(path)
                    content.append({
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": data
                        }
                    })
                except FileNotFoundError:
                    print(f"⚠️  Image not found: {path}")
        
        # Add PDFs
        if pdf_paths:
            for path in pdf_paths:
                try:
                    data, media_type = self._encode_file(path)
                    content.append({
                        "type": "document",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": data
                        }
                    })
                except FileNotFoundError:
                    print(f"⚠️  PDF not found: {path}")
        
        return content
    
    def _extract_file_ids(self, response) -> List[str]:
        """Extract file IDs from response content (supports both legacy and Agent Skills)."""
        file_ids = []

        for block in response.content:
            # Handle Agent Skills: bash_code_execution_tool_result
            if block.type == 'bash_code_execution_tool_result':
                if hasattr(block, 'content') and hasattr(block.content, 'content'):
                    # File is nested: block.content.content[0].file_id
                    for output_block in block.content.content:
                        if hasattr(output_block, 'file_id'):
                            file_ids.append(output_block.file_id)

            # Handle legacy: tool_use with code_execution
            elif block.type == 'tool_use' and block.name == 'code_execution':
                if hasattr(block, 'content'):
                    for content_block in block.content:
                        if hasattr(content_block, 'file_id'):
                            file_ids.append(content_block.file_id)

        return file_ids
    
    def _download_file(self, file_id: str, document_type: str = "docx") -> Optional[str]:
        """Download a file from the API and save it locally."""
        try:
            # Get file extension based on document type
            extension = document_type if document_type in ["docx", "xlsx", "pptx", "pdf"] else "docx"

            # Generate filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"legal_document_{timestamp}.{extension}"
            filepath = self.documents_dir / filename

            print(f"\n📥 Downloading file: {filename}")
            print(f"   File ID: {file_id}")

            # Download file content
            file_response = self.client.beta.files.download(
                file_id=file_id,
                betas=["files-api-2025-04-14"]
            )

            # Save to disk
            with open(filepath, "wb") as f:
                for chunk in file_response.iter_bytes():
                    f.write(chunk)

            # Get file size
            file_size = filepath.stat().st_size / 1024  # KB
            print(f"✅ File saved: {filepath}")
            print(f"   Size: {file_size:.1f} KB")

            return str(filepath)

        except Exception as e:
            print(f"❌ Error downloading file {file_id}: {str(e)}")
            import traceback
            traceback.print_exc()
            return None
    
    def chat(
        self,
        message: str,
        image_paths: List[str] = None,
        pdf_paths: List[str] = None,
        document_type: str = "docx"
    ) -> Tuple[str, List[str]]:
        """
        Send a message and get a response with automatic document downloads.
        
        Args:
            message: User message
            image_paths: List of image file paths to include
            pdf_paths: List of PDF file paths to include
            document_type: Type of document to create (docx, pdf, xlsx, pptx) - DEFAULT: docx
        
        Returns:
            Tuple of (Assistant's response text, List of downloaded file paths)
        """
        
        # Build user content
        user_content = self._build_user_content(message, image_paths, pdf_paths)
        
        # Add to conversation history
        self.conversation_history.append({
            "role": "user",
            "content": user_content if len(user_content) > 1 else message
        })
        
        # Prepare API call parameters - DOCUMENT CREATION ALWAYS ENABLED
        api_params = {
            "model": MODEL,
            "max_tokens": MAX_TOKENS,
            "temperature": TEMPERATURE,
            "system": SYSTEM_PROMPT,
            "messages": self.conversation_history,
            "tools": get_tools(),
            "betas": BETAS.copy(),
            "container": {
                "skills": [
                    {
                        "type": "anthropic",
                        "skill_id": document_type,
                        "version": "latest"
                    }
                ]
            }
        }
        
        downloaded_files = []
        
        # Tool loop
        while True:
            try:
                response = self.client.beta.messages.create(**api_params)
            except anthropic.APIError as e:
                error_msg = f"API Error: {str(e)}"
                print(f"❌ {error_msg}")
                return error_msg, []
            
            # Handle different stop reasons
            if response.stop_reason == "tool_use":
                # Add assistant response to history
                self.conversation_history.append({
                    "role": "assistant",
                    "content": response.content
                })
                
                # Process tool calls
                tool_results = []
                for block in response.content:
                    if block.type == "tool_use":
                        # Only handle our custom tools
                        if block.name == "recommend_advocates":
                            print(f"\n🔧 Calling tool: {block.name}")
                            print(f"   Input: {json.dumps(block.input, indent=2)}")
                            
                            result = process_tool_call(block.name, block.input)
                            
                            tool_results.append({
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": result
                            })
                
                # Add tool results to history
                if tool_results:
                    self.conversation_history.append({
                        "role": "user",
                        "content": tool_results
                    })
                    api_params["messages"] = self.conversation_history
                else:
                    break
            
            elif response.stop_reason == "end_turn":
                # Extract final response
                final_response = ""
                for block in response.content:
                    if hasattr(block, "text"):
                        final_response += block.text
                
                # Add to history
                self.conversation_history.append({
                    "role": "assistant",
                    "content": response.content
                })
                
                # Check for and download any files
                file_ids = self._extract_file_ids(response)
                for file_id in file_ids:
                    filepath = self._download_file(file_id, document_type)
                    if filepath:
                        downloaded_files.append(filepath)
                        self.downloaded_files.append({
                            "file_id": file_id,
                            "filepath": filepath,
                            "timestamp": datetime.now().isoformat()
                        })
                
                return final_response, downloaded_files
            
            elif response.stop_reason == "pause_turn":
                # Continue for long-running operations
                self.conversation_history.append({
                    "role": "assistant",
                    "content": response.content
                })
                api_params["messages"] = self.conversation_history
                continue
            
            else:
                # Handle max_tokens or other stop reasons
                final_response = ""
                for block in response.content:
                    if hasattr(block, "text"):
                        final_response += block.text
                
                self.conversation_history.append({
                    "role": "assistant",
                    "content": response.content
                })
                
                # Check for files even on unexpected stop
                file_ids = self._extract_file_ids(response)
                for file_id in file_ids:
                    filepath = self._download_file(file_id, document_type)
                    if filepath:
                        downloaded_files.append(filepath)
                
                return final_response, downloaded_files
        
        # Fallback
        return "I apologize, but I encountered an issue processing your request.", []
    
    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []
        print("🔄 Conversation history cleared.")
    
    def get_history(self) -> List[Dict]:
        """Get conversation history."""
        return self.conversation_history
    
    def get_downloaded_files(self) -> List[Dict[str, str]]:
        """Get list of all downloaded files in this session."""
        return self.downloaded_files


# ============================================================================
# INTERACTIVE CLI
# ============================================================================

def run_interactive_cli():
    """Run the interactive command-line interface."""
    
    print("=" * 70)
    print("🏛️  AI LEGAL ASSISTANT")
    print("=" * 70)
    print("""
Capabilities:
  • Client Interviewing & Counselling
  • Case Analysis & Strategy Development
  • Legal Document Drafting (ALWAYS ENABLED - docx, pdf, xlsx, pptx)
  • Advocate Recommendations
  • Legal Research (Web Search)
  • Document Analysis (Upload PDFs/Images)
  • Automatic Document Download & Saving

Commands:
  /clear     - Start new conversation
  /history   - Show conversation history
  /files     - Show downloaded files
  /quit      - Exit the assistant

Tips:
  • Ask about any legal matter
  • Request advocate recommendations for specific cases
  • Request any legal document and it will be automatically created and saved
  • Upload documents for analysis (use image_paths or pdf_paths parameters)
""")
    print("=" * 70)
    
    try:
        assistant = AILegalAssistant()
        print(f"\n📁 Documents will be saved to: {assistant.documents_dir.absolute()}")
    except anthropic.AuthenticationError:
        print("❌ Error: Invalid or missing API key.")
        print("   Set your API key: export ANTHROPIC_API_KEY='your-key'")
        return
    
    while True:
        try:
            user_input = input("\n👤 You: ").strip()
            
            if not user_input:
                continue
            
            # Handle commands
            if user_input.lower() == "/quit":
                print("\n👋 Thank you for using AI Legal Assistant. Goodbye!")
                break
            
            if user_input.lower() == "/clear":
                assistant.clear_history()
                continue
            
            if user_input.lower() == "/history":
                history = assistant.get_history()
                print(f"\n📜 Conversation history ({len(history)} messages):")
                for i, msg in enumerate(history):
                    role = "👤 User" if msg["role"] == "user" else "🤖 Assistant"
                    content = msg.get("content", "")
                    if isinstance(content, str):
                        preview = content[:100] + "..." if len(content) > 100 else content
                    else:
                        preview = "[Complex content]"
                    print(f"  {i+1}. {role}: {preview}")
                continue
            
            if user_input.lower() == "/files":
                files = assistant.get_downloaded_files()
                if files:
                    print(f"\n📄 Downloaded files ({len(files)}):")
                    for i, file_info in enumerate(files, 1):
                        print(f"  {i}. {file_info['filepath']}")
                        print(f"     Created: {file_info['timestamp']}")
                else:
                    print("\n📄 No files downloaded yet.")
                continue
            
            # Regular chat with auto document creation
            print("\n⏳ Processing...")
            response, files = assistant.chat(user_input)
            print(f"\n🤖 Assistant: {response}")
            
            if files:
                print(f"\n📄 Created {len(files)} document(s):")
                for filepath in files:
                    print(f"  • {filepath}")
            
        except KeyboardInterrupt:
            print("\n\n👋 Interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            print("   Please try again.")


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

def run_examples():
    """Run example queries to demonstrate functionality."""
    
    print("=" * 70)
    print("🧪 RUNNING EXAMPLE QUERIES")
    print("=" * 70)
    
    # Test 1: Direct tool test
    print("\n📌 Test 1: Direct Tool Test (recommend_advocates)")
    print("-" * 50)
    result = recommend_advocates(
        case_type="property",
        location="Gurugram",
        budget_range="medium",
        experience_min=10
    )
    print(result)
    
    # Test 2: Another tool test
    print("\n📌 Test 2: Family Case in Delhi")
    print("-" * 50)
    result = recommend_advocates(
        case_type="family",
        location="Delhi",
        specialization="divorce"
    )
    print(result)
    
    # Test 3: Criminal case
    print("\n📌 Test 3: Criminal Bail Case")
    print("-" * 50)
    result = recommend_advocates(
        case_type="bail",
        location="Delhi NCR",
        budget_range="high"
    )
    print(result)
    
    print("\n" + "=" * 70)
    print("✅ Example tests completed!")
    print("=" * 70)


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--test":
            run_examples()
        elif sys.argv[1] == "--help":
            print("""
AI Legal Assistant - Command Line Options

Usage:
    python ai_legal_assistant.py           # Run interactive CLI
    python ai_legal_assistant.py --test    # Run example tests
    python ai_legal_assistant.py --help    # Show this help

Environment Variables:
    ANTHROPIC_API_KEY    Your Anthropic API key (required)

Features:
    • Document creation ALWAYS ENABLED (default: docx)
    • Automatic file download and saving to 'generated_documents' folder
    • Support for docx, pdf, xlsx, pptx formats
    • Advocate recommendations with custom tool
    • Web search for legal research
    • Vision support for document analysis

For programmatic usage:
    from ai_legal_assistant import AILegalAssistant
    
    assistant = AILegalAssistant()
    response, files = assistant.chat("Draft a legal notice for cheque bounce")
    print(response)
    print(f"Files created: {files}")
""")
        else:
            print(f"Unknown option: {sys.argv[1]}")
            print("Use --help for usage information")
    else:
        # Check for API key
        if not os.environ.get("ANTHROPIC_API_KEY"):
            print("⚠️  Warning: ANTHROPIC_API_KEY not set")
            print("   Set it with: export ANTHROPIC_API_KEY='your-key'")
            print()
            print("Running example tests (no API key needed)...")
            run_examples()
        else:
            run_interactive_cli()