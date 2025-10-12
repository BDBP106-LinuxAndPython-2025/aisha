

def cell_metabolism(num_glucose, num_oxygen):
    def energy_output(glucose, oxygen):
        glucose_available=min(glucose,oxygen//6)
        return glucose_available*38

    atp_yield=energy_output(num_glucose, num_oxygen)
    return atp_yield
#test output
print(cell_metabolism(6,12))