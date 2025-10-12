import random
def protein_energy(temp, entropy=None,enthalpy=None):
    if entropy is None:
        entropy = random.random()
    if enthalpy is None:
        enthalpy = random.random()
    def calculate_free_energy(T,delta_S,delta_H):
        return delta_H - (T * delta_S)
    delta_G=calculate_free_energy(temp,entropy,enthalpy)
    if delta_G < 0:
        stability="stable"
    else:
        stability="unstable"
    return {"∆H":enthalpy,"T":temp,"∆S":entropy,"∆G":delta_G,"stability":stability}
print(protein_energy(19290))