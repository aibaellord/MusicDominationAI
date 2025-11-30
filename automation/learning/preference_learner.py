"""
Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction



Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction





Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction



Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction






Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction



Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction





Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction



Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction






Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction



Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction





Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction



Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction






Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction



Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction





Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction



Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction


Preference Learner
1-on-1 user preference learning system.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PreferenceLearner:
    """
    1-on-1 Preference Learning System.
    
    Capabilities:
    - Learn from every user action
    - Track all preferences
    - Real-time adaptation
    - Predict user needs
    - Personalize all systems
    """
    
    def __init__(self):
        """Initialize Preference Learner"""
        self.user_profiles: Dict[str, Dict[str, Any]] = {}
        
        logger.info("Preference Learner initialized")
    
    def learn_from_action(
        self,
        user_id: str,
        action_type: str,
        action_data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]] = None
    ):
        """Learn from user action"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {
                "preferences": {},
                "patterns": {},
                "history": []
            }
        
        profile = self.user_profiles[user_id]
        
        # Record action
        profile["history"].append({
            "action_type": action_type,
            "action_data": action_data,
            "outcome": outcome,
            "timestamp": datetime.now()
        })
        
        # Learn preferences
        self._update_preferences(user_id, action_type, action_data, outcome)
        
        # Detect patterns
        self._detect_user_patterns(user_id)
    
    def _update_preferences(
        self,
        user_id: str,
        action_type: str,
        data: Dict[str, Any],
        outcome: Optional[Dict[str, Any]]
    ):
        """Update user preferences"""
        profile = self.user_profiles[user_id]
        
        if action_type not in profile["preferences"]:
            profile["preferences"][action_type] = {
                "preferred_values": {},
                "avoided_values": {},
                "usage_count": 0
            }
        
        prefs = profile["preferences"][action_type]
        prefs["usage_count"] += 1
        
        # If outcome is positive, add to preferred
        if outcome and outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["preferred_values"]:
                    prefs["preferred_values"][key] = []
                prefs["preferred_values"][key].append(value)
        
        # If outcome is negative, add to avoided
        if outcome and not outcome.get("success", False):
            for key, value in data.items():
                if key not in prefs["avoided_values"]:
                    prefs["avoided_values"][key] = []
                prefs["avoided_values"][key].append(value)
    
    def _detect_user_patterns(self, user_id: str):
        """Detect patterns in user behavior"""
        profile = self.user_profiles[user_id]
        history = profile["history"]
        
        # Detect temporal patterns
        # Detect sequence patterns
        # Detect preference patterns
        
        if len(history) > 10:
            # Analyze recent actions
            recent = history[-10:]
            
            # Detect common sequences
            sequences = [h["action_type"] for h in recent]
            profile["patterns"]["common_sequences"] = sequences
    
    def get_preferences(self, user_id: str, action_type: Optional[str] = None) -> Dict[str, Any]:
        """Get user preferences"""
        if user_id not in self.user_profiles:
            return {}
        
        profile = self.user_profiles[user_id]
        
        if action_type:
            return profile["preferences"].get(action_type, {})
        
        return profile["preferences"]
    
    def predict_preference(
        self,
        user_id: str,
        action_type: str,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Predict user preference"""
        prefs = self.get_preferences(user_id, action_type)
        
        prediction = {}
        
        if prefs.get("preferred_values"):
            for key, values in prefs["preferred_values"].items():
                if values:
                    # Use most common or average
                    if isinstance(values[0], (int, float)):
                        prediction[key] = sum(values) / len(values)
                    else:
                        from collections import Counter
                        prediction[key] = Counter(values).most_common(1)[0][0]
        
        return prediction









