
"""NLP, intent recognition and TF-IDF retrieval for the HR Policy Assistant."""
import json, os, re
from datetime import datetime
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.stem import PorterStemmer

class HRPolicyAssistant:
    def __init__(self, policy_path):
        self.policy_path = policy_path
        self.stemmer = PorterStemmer()
        self.policies = self._load_policies()
        self.intents = {
            "greeting": ["hi", "hello", "hey", "good morning", "good afternoon"],
            "help": ["help", "what can you do", "support", "guide"],
            "thanks": ["thank", "thanks", "appreciate"],
        }
        self.vectorizer = TfidfVectorizer(
            preprocessor=self.preprocess_text,
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True
        )
        self._build_index()
        self.log_path = os.path.join(os.path.dirname(policy_path), "..", "logs", "interactions.jsonl")
        self.feedback_path = os.path.join(os.path.dirname(policy_path), "..", "logs", "feedback.jsonl")

    def _load_policies(self):
        with open(self.policy_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data["policies"]

    def preprocess_text(self, text):
        """Lowercase, normalize, tokenize and stem user/policy text."""
        tokens = re.findall(r"[a-zA-Z]+", str(text).lower())
        return " ".join(self.stemmer.stem(token) for token in tokens if len(token) > 1)

    def _build_index(self):
        self.policy_keys = list(self.policies.keys())
        documents = []
        for key in self.policy_keys:
            policy = self.policies[key]
            documents.append(" ".join([
                policy.get("title", ""),
                " ".join(policy.get("keywords", [])),
                policy.get("content", "")
            ]))
        self.policy_vectors = self.vectorizer.fit_transform(documents)

    def classify_intent(self, text):
        lowered = text.lower().strip()
        for intent, patterns in self.intents.items():
            if any(re.search(r"\b" + re.escape(p) + r"\b", lowered) for p in patterns):
                return intent
        # Explicit policy keywords provide a transparent intent label.
        for key, policy in self.policies.items():
            for keyword in policy.get("keywords", []):
                if keyword.lower() in lowered:
                    return key
        return "policy_search"

    def find_relevant_policy(self, query, threshold=0.08):
        vector = self.vectorizer.transform([query])
        scores = cosine_similarity(vector, self.policy_vectors)[0]
        best_idx = int(scores.argmax())
        score = float(scores[best_idx])
        if score >= threshold:
            return self.policy_keys[best_idx], score
        return None, score

    def get_response(self, user_input):
        intent = self.classify_intent(user_input)
        if intent == "greeting":
            return {"reply": "Hello! Welcome to the AI HR Policy Assistant. Ask me about leave, working hours, conduct, benefits, grievances or performance reviews.", "category": "greeting", "confidence": 1.0}
        if intent == "thanks":
            return {"reply": "You're welcome! Feel free to ask another HR policy question.", "category": "general", "confidence": 1.0}
        if intent == "help":
            topics = ", ".join(p["title"] for p in self.policies.values())
            return {"reply": "I can help with these topics: " + topics + ". Ask a question in your own words.", "category": "help", "confidence": 1.0}

        key, score = self.find_relevant_policy(user_input)
        if key:
            policy = self.policies[key]
            return {
                "reply": f"**{policy['title']}**\n\n{policy['content']}\n\n*For confirmation or case-specific guidance, contact your HR team.*",
                "category": key,
                "confidence": round(score, 3),
                "title": policy["title"]
            }
        return {
            "reply": "I couldn't find a sufficiently relevant policy for that question. Try asking about leave, working hours, code of conduct, benefits, grievance redressal or performance reviews. For an official interpretation, please contact your HR team.",
            "category": "fallback",
            "confidence": round(score, 3)
        }

    def log_interaction(self, question, category, confidence):
        os.makedirs(os.path.dirname(self.log_path), exist_ok=True)
        row = {"timestamp": datetime.now().isoformat(timespec="seconds"), "question": question, "category": category, "confidence": confidence}
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    def save_feedback(self, rating, comment):
        os.makedirs(os.path.dirname(self.feedback_path), exist_ok=True)
        with open(self.feedback_path, "a", encoding="utf-8") as f:
            f.write(json.dumps({"timestamp": datetime.now().isoformat(timespec="seconds"), "rating": rating, "comment": comment}, ensure_ascii=False) + "\n")

    def get_analytics(self):
        interactions = self._read_jsonl(self.log_path)
        feedback = self._read_jsonl(self.feedback_path)
        categories = Counter(row.get("category", "unknown") for row in interactions)
        return {
            "total_queries": len(interactions),
            "total_feedback": len(feedback),
            "helpful": sum(1 for x in feedback if x.get("rating") == "helpful"),
            "not_helpful": sum(1 for x in feedback if x.get("rating") == "not_helpful"),
            "categories": dict(categories),
            "recent": list(reversed(interactions[-10:]))
        }

    @staticmethod
    def _read_jsonl(path):
        if not os.path.exists(path):
            return []
        rows = []
        with open(path, encoding="utf-8") as f:
            for line in f:
                try: rows.append(json.loads(line))
                except json.JSONDecodeError: pass
        return rows

    def import_text_policy(self, filename, path):
        with open(path, encoding="utf-8") as f:
            content = f.read().strip()
        if not content:
            raise ValueError("The uploaded document is empty.")
        key = "uploaded_" + re.sub(r"[^a-z0-9]+", "_", os.path.splitext(filename.lower())[0]).strip("_")
        self.policies[key] = {"title": os.path.splitext(filename)[0], "keywords": ["uploaded policy", filename], "content": content}
        self._save_policies()
        self._build_index()

    def import_policy_json(self, path):
        with open(path, encoding="utf-8") as f:
            imported = json.load(f)
        new_policies = imported.get("policies", imported)
        if not isinstance(new_policies, dict) or not new_policies:
            raise ValueError("JSON must contain a non-empty 'policies' object.")
        for key, policy in new_policies.items():
            if not all(k in policy for k in ("title", "keywords", "content")):
                raise ValueError(f"Policy '{key}' must include title, keywords and content.")
            self.policies[key] = policy
        self._save_policies()
        self._build_index()

    def _save_policies(self):
        with open(self.policy_path, "w", encoding="utf-8") as f:
            json.dump({"policies": self.policies}, f, indent=2, ensure_ascii=False)
