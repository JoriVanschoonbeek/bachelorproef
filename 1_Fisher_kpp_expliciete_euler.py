import numpy as np
import matplotlib.pyplot as plt

def Fisher_KPP_vergelijking_expliciet(D, r, L, N, T, t):
    #T is de volledige tijd
    #L is de lengte
    #N is het aantal discretisatiepunten
    #dt is de lengte van een tijdstap

    dx = L/(N-1)        #de lengte van een discretisatiestap
    dt = T/t      #t is het aantal tijdstappen

    x = np.linspace(0,L,N)
    u = 1/(1+np.exp(x-10))

    u_new = np.zeros(N)

    term = D*dt/(dx**2)

    for k in range(t):
        for i in range(1,N-1):
            u_new[i] = dt * (D * ((u[i-1] - 2*u[i] + u[i+1])/(dx**2)) + r*u[i]*(1-u[i])) + u[i]
        u_new[0] = dt * (D * ((2*u[1] - 2*u[0])/(dx**2)) + r*u[0]*(1-u[0])) + u[0]
        u_new[N-1] = dt * (D * ((2*u[N-2] - 2*u[N-1])/(dx**2))  + r*u[N-1]*(1-u[N-1])) + u[N-1]

        u = u_new.copy()
        u_new = np.zeros(N)
     
        
        plt.clf()
        plt.plot(x, u)
        plt.ylim(0, 1.1)
        plt.xlim(0, L+0.01)
        plt.draw()
        plt.pause(0.0001)
#Fisher_KPP_vergelijking_expliciet(1, 1, 20, 200, 32, 150)
Fisher_KPP_vergelijking_expliciet(1,1,20,200,32,10000)


#randvoorwaarden nakijken!!!!!