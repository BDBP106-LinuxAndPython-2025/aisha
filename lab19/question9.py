import math
def population_growth(initial,rate, time):
    def exponential_growth(N0,r,t):
        e=math.e
        return N0 * e**(r * t)
    Nt=round(exponential_growth(initial,rate,time))
    return f"Population after {time} years: {Nt}"

print(population_growth(10000,0.6,15))