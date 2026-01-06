###### Hi VAKIL

###### AI-Powered Legal Services Platform

###### 

###### Vision Statement

###### Hi Vakil is an AI-powered legal services platform designed to democratize access to legal assistance in India. By combining advanced AI capabilities with a network of verified advocates, Hi Vakil bridges the gap between individuals seeking legal help and qualified legal professionals.

###### 

###### Problem Statement

###### India faces a significant access-to-justice gap with over 4 crore pending cases and a lawyer-to-population ratio of 1:1800. Key challenges include:

###### •	High cost of initial legal consultation prevents early legal intervention

###### •	Difficulty in finding the right advocate for specific case types

###### •	Language barriers in understanding legal procedures

###### •	Lack of 24/7 availability for urgent legal queries

###### •	Information asymmetry between clients and legal professionals

###### 

###### Solution Overview

###### Hi Vakil provides a three-pronged approach to solving these challenges:

###### AI Legal Assistant

###### Powered by Claude AI (Haiku model), the assistant conducts structured client interviews, provides legal counselling, analyzes cases, drafts preliminary legal documents, and recommends suitable advocates based on case requirements.

###### Advocate Network

###### A verified network of advocates across India with detailed profiles, specializations, and ratings. Advocates can accept/reject cases and seamlessly take over AI conversations with clients.

###### Multi-Channel Access

###### Clients can access services via WhatsApp (Twilio integration), mobile app, or web interface, ensuring accessibility across all demographics.

######  

###### Product Overview

###### Component	Platform	Primary Users	Key Functions

###### AI Legal Assistant	Backend Service	All Users	Interview, Counsel, Draft, Recommend

###### Client Interface	WhatsApp, Mobile, Web	Clients	Chat, Upload Docs, Select Advocates

###### Advocate Portal	Mobile App, Web	Advocates	Manage Cases, Chat with Clients/AI

###### Admin Dashboard	Web Application	Administrators	User Management, Analytics, Support

###### 

###### Core Value Propositions

###### For Clients

###### •	24/7 access to preliminary legal guidance

###### •	Reduced initial consultation costs through AI-powered screening

###### •	Data-driven advocate recommendations

###### •	Seamless transition from AI to human advocate

###### For Advocates

###### •	Pre-qualified client leads with complete case context

###### •	AI assistance for research and document drafting

###### •	Expanded client reach through platform visibility

###### •	Streamlined case management tools

######  

###### User Personas \& Roles

###### Client Persona

###### Profile	Individual seeking legal assistance for personal or business matters

###### Demographics	Age: 25-55, Urban/Semi-urban, Smartphone users, Hindi/English speakers

###### Pain Points	High consultation fees, difficulty finding right advocate, language barriers, time constraints

###### Goals	Quick legal guidance, affordable representation, transparent process, favorable outcome

###### Access Channels	WhatsApp (primary), Mobile App, Web Browser

###### Advocate Persona

###### Profile	Licensed advocate registered with State Bar Council

###### Experience	5-30 years practice, specialization in specific legal areas

###### Pain Points	Client acquisition costs, time spent on initial screening, research overhead

###### Goals	Quality client leads, efficient case preparation, practice growth, AI assistance

###### Access Channels	Mobile App (primary), Web Dashboard

###### Administrator Persona

###### Platform operators responsible for managing advocates, monitoring conversations, handling escalations, and ensuring platform quality and compliance.

######  

###### User Journeys \& Workflows

###### Client Journey: From Query to Advocate

###### Step	Action	System Response

###### Client sends message via WhatsApp/App	System creates session, routes to AI Assistant

###### AI greets client, establishes rapport	Explains confidentiality, sets expectations

###### Client describes legal issue	AI begins T-Funnel interview technique

###### AI asks open-ended questions	Gathers comprehensive case details

###### AI narrows with specific questions	Clarifies facts, timeline, parties involved

###### Client uploads documents (optional)	AI analyzes using vision capabilities

###### AI identifies legal issues	Classifies case type, jurisdiction

###### AI summarizes case understanding	Confirms facts with client

###### AI presents legal options	Explains consequences, risks, costs

###### AI drafts preliminary documents	Creates legal notice, application, etc.

###### AI recommends advocates	Uses recommend\_advocates tool with case profile

###### Client selects an advocate	System sends case to selected advocate

###### Advocate reviews full conversation	Has complete context of AI-client chat

###### &nbsp;	Advocate ACCEPTS case	Notifies client, advocate replaces AI in chat

###### &nbsp;	Advocate REJECTS case	Notifies client to select another advocate

###### Advocate continues conversation	Direct communication with client

###### Advocate uses AI assistance	Can chat with AI for research/drafting

######  

###### Advocate Dual Conversation Mode

###### Once an advocate accepts a case, they have access to two distinct conversation channels:

###### Mode A: Advocate-Client Conversation

###### •	Advocate seamlessly replaces AI in the existing conversation thread

###### •	Client sees continuous conversation (no visible handoff)

###### •	Advocate has access to complete AI-client conversation history

###### •	Messages are clearly marked for audit: \[AI] vs \[Advocate]

###### Mode B: Advocate-AI Conversation

###### •	Advocate can consult AI assistant privately for the case

###### •	AI has full case context from client conversation

###### •	Use cases: legal research, document drafting, case strategy

###### •	Confidential: This conversation is not visible to client

###### Important Design Decision

###### The dual conversation mode ensures advocates can leverage AI assistance while maintaining professional standards and client confidentiality. The AI in Mode B operates as an intelligent legal research assistant, not as a replacement for the advocate's professional judgment.

######  

###### Feature Specifications

###### AI Legal Assistant Features

###### Feature	Description	Priority

###### T-Funnel Interview	Structured questioning: Open -> Narrowing -> Closed

###### Active Listening	Content \& feeling reflections to build rapport

###### Multi-language Support	Hindi, English (expandable to regional languages)

###### Document Analysis	Vision-based analysis of uploaded legal documents

###### Context Preservation	Maintain conversation context across sessions

###### Case Classification	Auto-classify: Civil, Criminal, Family, Property, etc.

###### Options Analysis	Present all legal options with pros/cons

###### Risk Assessment	Communicate risks with probability percentages

###### Cost Estimation	Approximate legal fees and court costs

###### Timeline Guidance	Expected duration for different legal routes

###### Legal Notices	Section 80 CPC, Section 138 NI Act notices

###### Plaints	Civil suit plaints per Order VII CPC

###### Applications	Bail, Injunction, Maintenance applications

###### Affidavits	Standard affidavit formats

###### Conveyancing	Sale deed, Lease, Gift deed templates

###### Advocate Recommendation Tool

###### Feature	Description	Priority

###### Case Matching	Match case type to advocate specialization

###### Location Filter	Filter by city/district/jurisdiction

###### Budget Filter	Low/Medium/High fee range filtering

###### Experience Filter	Minimum years of experience

###### Language Filter	Match preferred communication language

###### Rating Display	Show advocate ratings and reviews

######  

###### Client Application Features

###### WhatsApp Interface (via Twilio)

###### Feature	Description	Priority

###### Text Messaging	Standard text conversation with AI/Advocate

###### Image Upload	Share legal document photos for analysis

###### PDF Sharing	Share PDF documents

###### Voice Messages	Transcribe and process voice messages

###### Session Management	Continue conversations across multiple sessions

###### 

###### Mobile App Features

###### Feature	Description	Priority

###### Chat Interface	Rich chat UI with AI/Advocate

###### Case Dashboard	View all cases and their status

###### Advocate Profiles	Browse recommended advocate profiles

###### Push Notifications	Alerts for advocate responses, case updates

###### Document Storage	Access generated legal documents

###### 

###### Web Application Features

###### Mirror of mobile app features with enhanced document viewing and management capabilities suitable for desktop use.

######  

###### Advocate Portal Features

###### Case Management

###### Feature	Description	Priority

###### Incoming Cases	View new case requests with AI conversation summary

###### Accept/Reject	Decision workflow with reason logging

###### Case History	Full AI-client conversation transcript

###### Active Cases	Dashboard of all accepted/ongoing cases

###### Client Communication	Continue conversation replacing AI

###### AI Assistant Mode	Private conversation with AI for case help

###### 

###### Profile Management

###### Feature	Description	Priority

###### Basic Info	Name, contact, Bar Council ID, photo

###### Specializations	Select practice areas and expertise

###### Court Registration	Courts where advocate practices

###### Fee Structure	Define fee ranges for different services

###### Availability	Set availability status and hours

###### Languages	Languages for client communication

###### 

###### Analytics Dashboard

###### Feature	Description	Priority

###### Cases Overview	Total cases, acceptance rate, completion rate

###### Client Ratings	View and respond to client reviews

###### Earnings Report	Revenue tracking and projections

###### Performance Metrics	Response time, case resolution stats

######  

###### Admin Dashboard Features

###### Feature	Description	Priority

###### Advocate Management	Verify, approve, suspend advocate accounts

###### Client Support	Handle escalations and complaints

###### Conversation Monitor	Review flagged conversations

###### Analytics	Platform-wide metrics and reports

###### Content Management	Update legal templates and knowledge base

###### Configuration	Manage system settings and parameters

######  

###### Technical Architecture

###### System Architecture Overview

###### The Vakil platform follows a microservices architecture with clear separation of concerns.

###### 

###### Service Components

###### Service	Technology	Responsibility

###### API Gateway	Routing, Auth, Rate Limiting

###### Auth Service	User authentication \& authorization

###### Conversation Service	Chat management, message routing

###### AI Service	Claude AI integration, tool handling

###### Advocate Service	Profile, search, recommendations

###### Document Service	Document generation \& storage

###### Notification Service	Push notifications, alerts

###### WhatsApp Service	WhatsApp message handling

###### Admin Service	Admin operations, analytics

###### 

######  

###### AI Integration Architecture

###### Claude AI Configuration

###### Parameter	Value	Rationale

###### Model	claude-haiku-4-5-20251001	Cost-effective, fast response

###### Max Tokens	8192	Sufficient for legal content

###### Temperature	0.1	Consistent, factual responses

###### Beta Features	code-execution, skills, web-search, files-api	Document generation

###### 

###### Custom Tools

###### Tool	Purpose	Input	Output

###### recommend\_advocates	Find suitable advocates	Case type, location, filters	Ranked advocate list

###### web\_search	Legal research	Search query	Relevant results

###### code\_execution	Document generation	Document type, data	Generated file

###### 

######  

###### Database Schema

###### Entity Relationship Overview

###### The database schema centers around the relationship between Users, Cases, Conversations, and Messages. Key relationships:

###### •	User has one Client OR Advocate profile (polymorphic)

###### •	Case belongs to one Client, may have one Advocate

###### •	Case has multiple Conversations (AI-Client, Advocate-Client, Advocate-AI)

###### •	Conversation has many Messages

######  

###### External Integrations

###### Twilio WhatsApp Integration

###### Configuration Requirements

###### Requirement	Details

###### Account Type	Twilio account with WhatsApp Business API access

###### Phone Number	Dedicated WhatsApp-enabled phone number

###### Webhook URL	HTTPS endpoint for incoming messages

###### Message Templates	Pre-approved templates for outbound messages

###### 

###### Message Flow

###### 1\. Client sends WhatsApp message to Vakil number

###### 2\. Twilio receives message and POST to our webhook

###### 3\. Webhook validates Twilio signature

###### 4\. System identifies/creates user and conversation

###### 5\. Message routed to AI Service for processing

###### 6\. AI response sent back via Twilio API

###### 7\. Twilio delivers response to client WhatsApp

###### 

###### Anthropic Claude AI Integration

###### API Configuration

###### Parameter	Value

###### API Endpoint	api.anthropic.com

###### Model	claude-haiku-4-5-20251001

###### Authentication	API Key (environment variable)

###### Rate Limits	As per Anthropic tier limits

###### 

###### Beta Features Used

###### •	code-execution-2025-08-25: For document generation via skills

###### •	skills-2025-10-02: Document creation skills (docx, pdf)

###### •	web-search-2025-03-05: Legal research capabilities

###### •	files-api-2025-04-14: File download and management

###### 

###### Payment Gateway Integration

###### Integration with Razorpay/PayU for handling advocate fee payments. Features include:

###### •	UPI, Credit/Debit Card, Net Banking support

###### •	Automated invoice generation

######  

###### Core AI assistant and basic advocate matching

###### Advocate onboarding and case management

###### Native mobile experiences

###### Analytics, payments, and expansion

###### 

###### 

###### Glossary

###### Term	Definition

###### T-Funnel Technique	Interview method: Open questions → Narrowing → Closed

###### Handoff	Transition of conversation from AI to human advocate

###### Case Profile	Structured summary of legal case for advocate matching

###### Tool Use	AI capability to execute specific functions (recommend)

###### Skill	Anthropic's document generation capability (docx, pdf, etc.)

###### 

###### Case Type Taxonomy

###### Primary Type	Sub-Types

###### Civil	Property, Contract, Injunction, Specific Performance, Recovery

###### Criminal	Bail, White Collar, Cyber Crime, POCSO, NDPS

###### Family	Divorce, Child Custody, Maintenance, Domestic Violence

###### Property	Land Acquisition, Mutation, Revenue, Title Disputes

###### Consumer	Product Liability, Service Deficiency, Unfair Trade

###### Corporate	Company Law, Taxation, Commercial, Arbitration

###### Constitutional	Writ Petitions, PIL, Fundamental Rights

###### Labor	Industrial Disputes, Wrongful Termination, PF/ESI

###### 

###### Reference Documents

###### •	AI Legal Assistant Source Code

###### •	Anthropic Claude API Documentation

###### •	Twilio WhatsApp API Documentation

