"""
Prisoner's Dilemma Strategies

This module defines various strategies for the Iterated Prisoner's Dilemma.
Includes both "nice" (cooperative) and "nasty" (defective) strategies.
"""

import random
from abc import ABC, abstractmethod


class Strategy(ABC):
    """Base class for all strategies."""
    
    def __init__(self, name):
        self.name = name
        self.history = []  # Own action history
        self.opponent_history = []  # Opponent's action history
        self.total_payoff = 0
    
    @abstractmethod
    def choose_action(self, iteration):
        """
        Choose action for current iteration.
        
        Returns:
        --------
        str: 'C' for Cooperate, 'D' for Defect
        """
        pass
    
    def update_history(self, my_action, opponent_action):
        """Update history after a round."""
        self.history.append(my_action)
        self.opponent_history.append(opponent_action)
    
    def reset(self):
        """Reset strategy for a new game."""
        self.history = []
        self.opponent_history = []
        self.total_payoff = 0


# ==================== NICE STRATEGIES ====================

class AlwaysCooperate(Strategy):
    """Always cooperate (nice but naive)."""
    
    def __init__(self):
        super().__init__("Always Cooperate")
    
    def choose_action(self, iteration):
        return 'C'


class TitForTat(Strategy):
    """Start by cooperating, then copy opponent's last move (nice, forgiving)."""
    
    def __init__(self):
        super().__init__("Tit-for-Tat")
    
    def choose_action(self, iteration):
        if iteration == 0:
            return 'C'
        return self.opponent_history[-1]


class TitForTwoTats(Strategy):
    """Cooperate unless opponent defects twice in a row (nice, more forgiving)."""
    
    def __init__(self):
        super().__init__("Tit-for-Two-Tats")
    
    def choose_action(self, iteration):
        if iteration < 2:
            return 'C'
        # Defect only if opponent defected in last two rounds
        if self.opponent_history[-1] == 'D' and self.opponent_history[-2] == 'D':
            return 'D'
        return 'C'


class GenerousTitForTat(Strategy):
    """Like Tit-for-Tat but sometimes forgives defections (nice, generous)."""
    
    def __init__(self, forgiveness_prob=0.1):
        super().__init__("Generous Tit-for-Tat")
        self.forgiveness_prob = forgiveness_prob
    
    def choose_action(self, iteration):
        if iteration == 0:
            return 'C'
        if self.opponent_history[-1] == 'D':
            # Forgive with some probability
            if random.random() < self.forgiveness_prob:
                return 'C'
            return 'D'
        return 'C'


class Pavlov(Strategy):
    """Win-stay, lose-shift strategy (nice, adaptive)."""
    
    def __init__(self):
        super().__init__("Pavlov (Win-Stay-Lose-Shift)")
    
    def choose_action(self, iteration):
        if iteration == 0:
            return 'C'
        # If last round was successful (both cooperated or I defected while opponent cooperated)
        last_my = self.history[-1]
        last_opp = self.opponent_history[-1]
        
        # Success means: (C,C) = reward, or (D,C) = temptation
        if (last_my == 'C' and last_opp == 'C') or (last_my == 'D' and last_opp == 'C'):
            return last_my  # Stay with same action
        else:
            # Change action
            return 'D' if last_my == 'C' else 'C'


# ==================== NASTY STRATEGIES ====================

class AlwaysDefect(Strategy):
    """Always defect (nasty, exploitative)."""
    
    def __init__(self):
        super().__init__("Always Defect")
    
    def choose_action(self, iteration):
        return 'D'


class Random(Strategy):
    """Randomly choose cooperate or defect with 50/50 probability."""
    
    def __init__(self):
        super().__init__("Random")
    
    def choose_action(self, iteration):
        return 'D' if random.random() < 0.5 else 'C'


class Grudger(Strategy):
    """Cooperate until opponent defects, then always defect (nasty, vengeful)."""
    
    def __init__(self):
        super().__init__("Grudger (Never Forgive)")
    
    def choose_action(self, iteration):
        if iteration == 0:
            return 'C'
        # If opponent ever defected, always defect
        if 'D' in self.opponent_history:
            return 'D'
        return 'C'


class SuspiciousTitForTat(Strategy):
    """Start by defecting, then copy opponent (nasty, suspicious)."""
    
    def __init__(self):
        super().__init__("Suspicious Tit-for-Tat")
    
    def choose_action(self, iteration):
        if iteration == 0:
            return 'D'
        return self.opponent_history[-1]


class HardMajority(Strategy):
    """Defect if opponent defected more than cooperated (nice but statistical - never defects first)."""
    
    def __init__(self):
        super().__init__("Hard Majority")
    
    def choose_action(self, iteration):
        if iteration == 0:
            return 'C'
        # Count defects vs cooperations
        defects = sum(1 for a in self.opponent_history if a == 'D')
        cooperations = sum(1 for a in self.opponent_history if a == 'C')
        
        if defects > cooperations:
            return 'D'
        return 'C'


class SoftMajority(Strategy):
    """Defect if opponent defected more than cooperated, but more forgiving (nice but statistical - never defects first)."""
    
    def __init__(self):
        super().__init__("Soft Majority")
    
    def choose_action(self, iteration):
        if iteration == 0:
            return 'C'
        if iteration < 5:
            # Need some history first
            return 'C'
        
        # Count defects vs cooperations
        defects = sum(1 for a in self.opponent_history if a == 'D')
        cooperations = sum(1 for a in self.opponent_history if a == 'C')
        
        # More forgiving: defect only if defects are significantly more
        if defects > cooperations * 1.2:  # 20% threshold
            return 'D'
        return 'C'


class NaiveProber(Strategy):
    """Like Tit-for-Tat but occasionally defects to test opponent."""
    
    def __init__(self, probe_prob=0.1):
        super().__init__("Naive Prober")
        self.probe_prob = probe_prob
    
    def choose_action(self, iteration):
        if iteration == 0:
            return 'C'
        
        # Occasionally probe by defecting
        if random.random() < self.probe_prob:
            return 'D'
        
        # Otherwise, copy opponent's last move (like Tit-for-Tat)
        return self.opponent_history[-1]


class RemorsefulProber(Strategy):
    """Like Naive Prober but shows remorse if opponent retaliates."""
    
    def __init__(self, probe_prob=0.1):
        super().__init__("Remorseful Prober")
        self.probe_prob = probe_prob
        self.remorse_mode = False
    
    def reset(self):
        """Reset strategy for a new game."""
        super().reset()
        self.remorse_mode = False
    
    def choose_action(self, iteration):
        if iteration == 0:
            self.remorse_mode = False
            return 'C'
        
        # If in remorse mode (we probed and opponent retaliated), cooperate
        if self.remorse_mode:
            self.remorse_mode = False  # Reset after showing remorse
            return 'C'
        
        # Occasionally probe by defecting
        if random.random() < self.probe_prob:
            return 'D'
        
        # Check if we probed last round and opponent retaliated
        if iteration > 0 and len(self.history) > 0:
            if self.history[-1] == 'D' and self.opponent_history[-1] == 'D':
                # We probed, opponent retaliated - show remorse next round
                self.remorse_mode = True
        
        # Otherwise, copy opponent's last move (like Tit-for-Tat)
        return self.opponent_history[-1]


class Gradual(Strategy):
    """
    Cooperate until opponent defects, then defect a number of times
    equal to opponent's total defections, followed by two cooperations.
    """
    
    def __init__(self):
        super().__init__("Gradual")
        self.defect_count = 0
        self.cooperate_count = 0
        self.opponent_defect_total = 0
    
    def reset(self):
        """Reset strategy for a new game."""
        super().reset()
        self.defect_count = 0
        self.cooperate_count = 0
        self.opponent_defect_total = 0
    
    def choose_action(self, iteration):
        if iteration == 0:
            self.defect_count = 0
            self.cooperate_count = 0
            self.opponent_defect_total = 0
            return 'C'
        
        # Track opponent's total defections
        if self.opponent_history[-1] == 'D':
            self.opponent_defect_total += 1
        
        # If we're in defect phase
        if self.defect_count > 0:
            self.defect_count -= 1
            return 'D'
        
        # If we're in cooperation phase (after defecting)
        if self.cooperate_count > 0:
            self.cooperate_count -= 1
            return 'C'
        
        # If opponent defected, start defect phase
        if self.opponent_history[-1] == 'D':
            self.defect_count = self.opponent_defect_total - 1  # Defect this many times
            self.cooperate_count = 2  # Then cooperate twice
            return 'D'
        
        # Otherwise cooperate
        return 'C'


class Adaptive(Strategy):
    """Adapts based on recent opponent behavior (mixed)."""
    
    def __init__(self, memory=5):
        super().__init__("Adaptive")
        self.memory = memory
    
    def choose_action(self, iteration):
        if iteration == 0:
            return 'C'
        
        # Look at last 'memory' rounds
        recent = self.opponent_history[-self.memory:]
        if len(recent) == 0:
            return 'C'
        
        # If mostly defections, defect; otherwise cooperate
        defect_count = sum(1 for a in recent if a == 'D')
        if defect_count > len(recent) / 2:
            return 'D'
        return 'C'

