import os
import inspect

def validate(**dkwargs):
    def decorator_wrapper(f):
        def wrapper(*args, **kwargs):
            sig = inspect.signature(f)
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()
            for key, rng in dkwargs.items():
                value = bound.arguments[key]
                assert value >= rng[0], f"Value {value} for {key} is too small"
                assert value <= rng[1], f"Value {value} for {key} is too big"
            f(*args, **kwargs)
        return wrapper
    return decorator_wrapper

def logflow(f):
    def wrapper(*args, **kwargs):
        aff = kwargs.get("eff") if kwargs else args[1]
        print("Effluent before: ", aff)
        eff = f(*args, **kwargs)
        print("Effluent after: ", eff)
        return eff
    return wrapper


class Effluent:
    def __init__(self, flow: float, bod: float, do: float, coarse_solids: float):
        self.flow = flow # m³/s
        self.bod = bod
        self.do = do
        self.coarse_solids = coarse_solids # L/1000m³

    def __str__(self):
        return f"BOD={self.bod} | DO={self.do} | COARSE_SOLIDS={self.coarse_solids}"


class Component:
    def __init__(self):
        pass


class Process:
    def __init__(self):
        pass
