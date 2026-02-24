from basics.base_models import validate, Component, Effluent
from flow.processes import CoarseSolidRetention

class Screen(Component):
    @validate(bar_thickness=(5., 15.), bar_length=(25., 65.))
    def __init__(self, bar_thickness: float, bar_length: float, spacing: float):
        self.bar_thickness = bar_thickness
        self.bar_length = bar_length
        self.spacing = spacing
        self.components = [CoarseSolidRetention(bar_spacing=spacing)]

    def proceed(self, aff: Effluent):
        for p in self.components:
            eff = p.proceed(aff)
            aff = eff
        return eff

class Screening(Component):
    def __init__(self, components: list):
        self.components = components

    def proceed(self, aff: Effluent):
        for p in self.components:
            eff = p.proceed(aff)
            aff = eff
        return eff

if __name__ == "__main__":
    effluent = Effluent(flow=100., bod=20., do=50., coarse_solids=76.)

    screen = Screen(5., 30., 15.)
    screening = Screening([screen, screen])
    screening.proceed(effluent)
    print("OK")