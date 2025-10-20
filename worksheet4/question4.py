def enzyme_activity(name, subs_conc):
    def michelis_menten(Vmax, Km):
        return (Vmax * subs_conc) / (Km + subs_conc)
    # Example parameters for demonstration
    Vmax = 100
    Km = 50
    rate = michelis_menten(Vmax, Km)
    print(f"Enzyme: {name}, Substrate concentration: {subs_conc}, Reaction rate: {rate}")
    return rate
# Example usage
enzyme_activity("Lactase", 30)
