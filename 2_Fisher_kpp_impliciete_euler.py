import numpy as np
import matplotlib.pyplot as plt

def Fisher_KPP_vergelijking_impliciet(D,r,L,N,T,t):
    dx = L/(N-1)        
    dt = T/t
    x = np.linspace(0,L,N)
    u = 1/(1+np.exp(x-5))

    term = (dt * D) / dx**2
    
    waarde_nevendiagonaal = -term

    for k in range(t):              
        hoofddiagonaal = 1 + 2*term - dt*r*(1-u)
        A = np.diag(hoofddiagonaal) + np.diag(waarde_nevendiagonaal*np.ones(N-1),1) + np.diag(waarde_nevendiagonaal*np.ones(N-1),-1)
        A[0,1] *= 2                          
        A[N-1,N-2] *= 2

        u_new = np.linalg.solve(A,u)
        u = u_new.copy()
        plt.clf()
        plt.plot(x, u_new)
        plt.ylim(0, 1.1)
        plt.xlim(0, L+0.01)
        plt.xlabel('x')
        plt.ylabel('u(x,t)')
        plt.draw()
        plt.pause(0.00001)

        # midden opslaan
        if k == t // 7:
            plt.savefig("midden_plot.png")
            print("Plot opgeslagen op halverwege!")
            break
#print(Fisher_KPP_vergelijking_impliciet(1, 3, 20, 50, 10, 500))
