
# Project Report: AI HR Policy Assistant

**Task ID:** AI-RH-010  
**Student Code:** DAS016486

## 1. Introduction
The AI HR Policy Assistant is a conversational application that helps employees find information in a structured HR policy knowledge base. It accepts natural-language questions and retrieves the most relevant policy category using text preprocessing and information-retrieval techniques.

## 2. Objectives
- Apply NLP preprocessing and intent recognition.
- Organize HR information in a JSON knowledge base.
- Retrieve relevant policy content using TF-IDF and cosine similarity.
- Generate useful answers and fallback responses.
- Provide a simple web interface and basic usage analytics.

## 3. Technology Stack
Python, Flask, NLTK (Porter Stemmer), Scikit-learn, TF-IDF, cosine similarity, JSON, HTML, CSS and JavaScript.

## 4. System Workflow
The application receives an employee question, normalizes and tokenizes its text, applies stemming, checks simple conversation intents and then searches the policy index. The question vector is compared with each policy vector using cosine similarity. When the best score reaches the configured threshold, the relevant policy is returned; otherwise, a fallback answer is displayed. Query metadata and feedback are stored in JSONL files.

## 5. Implemented Modules
- Policy knowledge base: six sample categories.
- NLP preprocessing: lowercase normalization, token extraction and stemming.
- Intent recognition: greeting/help/thanks and policy-topic patterns.
- Information retrieval: TF-IDF vectorization and cosine similarity.
- Chat interface: suggested questions, chat messages and feedback.
- Admin: query/feedback counts, category analytics and document upload.

## 6. Testing
Suggested test cases include greeting, leave balance, work timings, code of conduct, insurance benefits, grievance process, performance review and an unrelated query to verify fallback handling. The README provides the local run process.

## 7. Conclusion
The project demonstrates a lightweight HR policy chatbot without a relational database. Its JSON knowledge base can be updated, while the retrieval index is rebuilt when new policy documents are uploaded. Before real deployment, the sample policy content must be replaced with approved organizational documents and the admin credentials/security configuration must be changed.

**Limitation:** This is a learning prototype. Retrieval confidence is a similarity score, not a guarantee of factual correctness. It does not replace HR review or legal advice.
