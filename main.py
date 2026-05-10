import matplotlib.pyplot as plt

#Ces données appartiennent à Gehravik

x = [1,2,3,4]
y = [10,20,15,30]

plt.figure(figsize=(6,4))
plt.plot(x, y, marker='o') # Cette fonction dessine une ligne
plt.title("TEBO Graph")  # Cette fonction est le titre du graphique
plt.xlabel("X axis") # Nom de l'axe X
plt.ylabel("Y axis") # Nom de l'axe Y
plt.grid(True) # Allume le réseau
plt.show() #Cette fonction affiche le graphique
