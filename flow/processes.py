from basics.base_models import validate, logflow, Process, Effluent

class SolidRetention(Process):
    def __init__(self):
        pass

class CoarseSolidRetention(SolidRetention):
    def __init__(self, bar_spacing: float):
        s = bar_spacing
        if 12.5 <= s < 20:
            self.removal = 50
        elif 20 <= s < 25:
            self.removal = 38
        elif 25 <= s < 35:
            self.removal = 23
        elif 35 <= s < 40:
            self.removal = 12
        elif 40 <= s < 50:
            self.removal = 9
        else:
            self.removal = 6
    @logflow
    def proceed(self, eff: Effluent):
        # Q: m³/s ; R: L/1000m³
        eff.coarse_solids = max(0, eff.coarse_solids - self.removal)
        return eff