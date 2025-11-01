
class YelloTax():
    def __init__(self,site_web,nom_fichier):
        self.site_web = site_web
        self.nom_fichier = nom_fichier

if __name__=='__main__':
    parametre = {"site_web":'','nom_fichier':''}
    taxi = YelloTax(parametre)