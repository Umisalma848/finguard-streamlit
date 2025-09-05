import pandas as pd
import re
from typing import Dict, List, Any
import os

class FraudDetector:
    """
    Fraud detection system for securities market content analysis.
    Checks advisor credentials and scans for suspicious keywords.
    """
    
    def __init__(self):
        """Initialize the fraud detector with suspicious keywords and load advisor data."""
        
        # Suspicious keywords that indicate potential fraud
        self.suspicious_keywords = [
            # Guarantee/Promise patterns
            "guaranteed returns", "guaranteed profit", "sure shot", "100% guaranteed",
            "risk-free", "no risk", "zero risk", "cannot lose", "never fails",
            
            # Unrealistic claims
            "double your money", "triple your investment", "10x returns", "500% returns",
            "overnight success", "instant profit", "quick money", "easy money",
            
            # Insider/Exclusive claims
            "insider information", "insider tip", "exclusive tip", "secret strategy",
            "hidden opportunity", "confidential", "inside news", "leaked info",
            
            # SEBI/Regulatory misuse
            "sebi approved", "government backed", "rbi endorsed", "official recommendation",
            
            # Pressure tactics
            "limited time", "hurry up", "don't miss", "last chance", "urgent",
            "only today", "expires soon", "limited seats", "few slots left",
            
            # Investment schemes
            "ponzi", "pyramid", "chain letter", "mlm opportunity", "network marketing",
            
            # Unrealistic consistency
            "always profitable", "never lost", "100% accuracy", "perfect track record",
            "winning streak", "unbeatable strategy", "foolproof method",
            
            # Suspicious platforms
            "telegram tips", "whatsapp group", "private channel", "vip group",
            "premium signals", "paid tips", "subscription required"
        ]
        
        # Load registered advisors data
        self.registered_advisors = self._load_advisors_data()
    
    def _load_advisors_data(self) -> pd.DataFrame:
        """Load registered advisors from CSV file or create mock data."""
        csv_path = "data/mock_advisors.csv"
        
        # Create directory if it doesn't exist
        os.makedirs("data", exist_ok=True)
        
        # Create mock data if file doesn't exist
        if not os.path.exists(csv_path):
            mock_data = {
                'name': [
                    'Alice Verma', 'Rohit Singh', 'Priya Sharma', 'Vikash Kumar',
                    'Sneha Patel', 'Arjun Reddy', 'Kavita Joshi', 'Rahul Gupta',
                    'Meera Iyer', 'Sanjay Khanna', 'Deepak Shah', 'Anita Roy'
                ],
                'reg_no': [
                    'REG-12345', 'REG-67890', 'REG-11111', 'REG-22222',
                    'REG-33333', 'REG-44444', 'REG-55555', 'REG-66666',
                    'REG-77777', 'REG-88888', 'REG-99999', 'REG-10101'
                ],
                'org': [
                    'TrustInvest Advisors', 'BlueStreet Research', 'Alpha Capital',
                    'SecureWealth Partners', 'GoldenBridge Investments', 'ProFin Solutions',
                    'WealthGuard Advisors', 'SmartMoney Consultants', 'PrimeInvest Corp',
                    'EliteWealth Management', 'SafeHarbor Financial', 'VisionWealth Advisors'
                ]
            }
            df = pd.DataFrame(mock_data)
            df.to_csv(csv_path, index=False)
            return df
        else:
            return pd.read_csv(csv_path)
    
    def check_credentials(self, name: str) -> tuple:
        """
        Check if advisor is registered in the database.
        
        Args:
            name (str): Name of the advisor to check
            
        Returns:
            tuple: (is_registered: bool, advisor_info: dict or None)
        """
        if not name or name.strip() == "":
            return False, None
        
        # Normalize name for comparison (case-insensitive)
        name_lower = name.lower().strip()
        
        # Check if name exists in registered advisors
        for idx, row in self.registered_advisors.iterrows():
            if row['name'].lower() == name_lower:
                return True, {
                    'name': row['name'],
                    'reg_no': row['reg_no'],
                    'org': row['org']
                }
        
        return False, None
    
    def scan_keywords(self, text: str) -> tuple:
        """
        Scan text for suspicious keywords and patterns.
        
        Args:
            text (str): Text content to analyze
            
        Returns:
            tuple: (keyword_flags: int, detected_keywords: list, risk_score: int)
        """
        if not text:
            return 0, [], 0
        
        text_lower = text.lower()
        detected_keywords = []
        risk_score = 0
        
        # Check for suspicious keywords
        for keyword in self.suspicious_keywords:
            if keyword.lower() in text_lower:
                detected_keywords.append(keyword)
                
                # Assign different risk scores based on keyword severity
                if keyword in ["guaranteed returns", "insider information", "ponzi", "pyramid"]:
                    risk_score += 25  # High risk keywords
                elif keyword in ["sure shot", "risk-free", "double your money"]:
                    risk_score += 15  # Medium-high risk
                elif keyword in ["telegram tips", "premium signals", "limited time"]:
                    risk_score += 10  # Medium risk
                else:
                    risk_score += 5   # Lower risk keywords
        
        # Additional pattern checks
        
        # Check for percentage patterns (unrealistic returns)
        percentage_pattern = r'(\d{2,})\s*%|\b(\d{2,})\s*percent'
        percentage_matches = re.findall(percentage_pattern, text_lower)
        for match in percentage_matches:
            percentage = int(match[0] or match[1])
            if percentage > 50:  # Unrealistic returns
                risk_score += 20
                detected_keywords.append(f"{percentage}% returns (unrealistic)")
        
        # Check for money multiplier patterns
        multiplier_pattern = r'(\d+)x\s*(return|profit|money)|multiply.*(\d+)\s*times'
        if re.search(multiplier_pattern, text_lower):
            risk_score += 20
            detected_keywords.append("money multiplier claims")
        
        # Check for urgency/pressure words
        urgency_words = ["hurry", "urgent", "limited", "expires", "deadline", "last chance"]
        urgency_count = sum(1 for word in urgency_words if word in text_lower)
        if urgency_count >= 2:
            risk_score += 15
            detected_keywords.append("high pressure tactics")
        
        # Cap the risk score at 100
        risk_score = min(risk_score, 100)
        
        return len(detected_keywords), list(set(detected_keywords)), risk_score
    
    def calculate_overall_risk(self, is_registered: bool, keyword_risk_score: int) -> tuple:
        """
        Calculate overall risk assessment.
        
        Args:
            is_registered (bool): Whether advisor is registered
            keyword_risk_score (int): Risk score from keyword analysis
            
        Returns:
            tuple: (total_risk_score: int, severity: str)
        """
        # Base score starts with keyword risk
        total_score = keyword_risk_score
        
        # Add penalty for unregistered advisor
        if not is_registered:
            total_score += 30  # Significant penalty for unregistered advisor
        
        # Ensure score doesn't exceed 100
        total_score = min(total_score, 100)
        
        # Determine severity
        if total_score >= 60:
            severity = "HIGH"
        else:
            severity = "LOW"
        
        return total_score, severity
    
    def analyze_post(self, author: str, text: str, source: str, url: str = "") -> Dict[str, Any]:
        """
        Complete fraud analysis of a social media post.
        
        Args:
            author (str): Name of the post author
            text (str): Post content
            source (str): Platform source
            url (str): Optional URL of the post
            
        Returns:
            dict: Complete analysis results
        """
        # Check credentials
        is_registered, advisor_info = self.check_credentials(author)
        
        # Scan for suspicious keywords
        keyword_flags, detected_keywords, keyword_risk = self.scan_keywords(text)
        
        # Calculate overall risk
        total_risk, severity = self.calculate_overall_risk(is_registered, keyword_risk)
        
        # Create text preview (first 100 characters)
        text_preview = text[:100] + "..." if len(text) > 100 else text
        
        # Compile results
        result = {
            'author': author,
            'source': source,
            'url': url,
            'post_preview': text_preview,
            'full_text': text,
            'is_registered': is_registered,
            'advisor_info': advisor_info,
            'keyword_flags': keyword_flags,
            'detected_keywords': detected_keywords,
            'keyword_risk_score': keyword_risk,
            'registration_penalty': 0 if is_registered else 30,
            'risk_score': total_risk,
            'severity': severity
        }
        
        return result
    
    def get_registered_advisors(self) -> pd.DataFrame:
        """Return the list of registered advisors."""
        return self.registered_advisors.copy()
    
    def add_advisor(self, name: str, reg_no: str, org: str) -> bool:
        """
        Add a new advisor to the registered list.
        
        Args:
            name (str): Advisor name
            reg_no (str): Registration number
            org (str): Organization name
            
        Returns:
            bool: Success status
        """
        try:
            new_row = pd.DataFrame({
                'name': [name],
                'reg_no': [reg_no], 
                'org': [org]
            })
            self.registered_advisors = pd.concat([self.registered_advisors, new_row], 
                                               ignore_index=True)
            
            # Save to CSV
            csv_path = "data/mock_advisors.csv"
            self.registered_advisors.to_csv(csv_path, index=False)
            return True
        except Exception as e:
            print(f"Error adding advisor: {e}")
            return False
    
    def get_keyword_categories(self) -> Dict[str, List[str]]:
        """Return suspicious keywords organized by categories."""
        return {
            'Guarantees': [kw for kw in self.suspicious_keywords if 'guaranteed' in kw or 'sure' in kw],
            'Unrealistic Claims': [kw for kw in self.suspicious_keywords if any(x in kw for x in ['double', 'triple', 'overnight'])],
            'Insider Information': [kw for kw in self.suspicious_keywords if any(x in kw for x in ['insider', 'exclusive', 'secret'])],
            'Pressure Tactics': [kw for kw in self.suspicious_keywords if any(x in kw for x in ['limited', 'urgent', 'hurry'])],
            'Platform Indicators': [kw for kw in self.suspicious_keywords if any(x in kw for x in ['telegram', 'whatsapp', 'premium'])]
        }