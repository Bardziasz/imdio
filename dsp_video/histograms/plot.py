import matplotlib.pyplot as plt

def plot_hist(hist_list):


    plt.figure("Hue")
    for i, (h,s,v,p) in enumerate(hist_list):
        plt.plot(h,label=f'H{i}{p}')
        plt.title("Hue")
        plt.legend()
        
    plt.figure("Saturation")
    for i, (h,s,v,p) in enumerate(hist_list):
        plt.plot(s,label=f'S{i}{p}')
        plt.title("Saturation")
        plt.legend()
        
    plt.figure("Volume")
    for i, (h,s,v,p) in enumerate(hist_list):
        plt.plot(v,label=f'V{i}{p}')
        plt.title("Volume")
        plt.legend()
    
    plt.show()