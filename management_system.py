from abc import ABC, abstractmethod

class Personne(ABC):

    def __init__(self, nom, prenom, cin):
        self.nom = nom 
        self.prenom = prenom
        self.cin = cin

    def __str__(self):
        return f"{self.prenom} {self.nom}"
    
    @abstractmethod
    def role(self):
        pass
    
class Etudiant(Personne):

    def __init__(self, nom, prenom, cin, code_permanent, date_inscription, cours_inscrits):
        super().__init__(nom, prenom, cin)
        self.code_permanent = code_permanent
        self.date_inscription = date_inscription
        self.cours_inscrits = cours_inscrits

    def inscrire_cours(self, cours):
        """
        On vérifie d'abord si le cours n'est pas dans cours_inscrits,
        si c'est vérifié on met le cours dans cours_inscrits sinon
        on affiche un message en lui disant que le cours existe déjà
        """
        if cours not in self.cours_inscrits:
            self.cours_inscrits.append(cours)
            print("Le cours a bien été ajouté!")
        else:
            print("Le cours est déjà dans cours inscrits")
    
    def inscrire_cours(self, cours, nombre_places_restantes):
        if len(self.cours_inscrits) >= 10:
            print("Vous avez atteint le nombres maximum de cours")
        else:
            if nombre_places_restantes == 0:
                print("Vous n'avez pas de place pour s'inscrire à ce cours")
            else:
                self.inscrire_cours(cours)
            
    def role(self):
        return "Etudiant"

    def __str__(self):
        return f"{self.role()} : {super().__str__()} \nCours inscrits: {self.cours_inscrits} \nCode permanent: {self.code_permanent} \nDate d'inscription: {self.date_inscription}"
    
    @staticmethod
    def get_max_cours():
        return 10

class Formateur(Personne):

    def __init__(self, nom, prenom, cin, specialite, salaire, liste_cours):
        super().__init__(nom, prenom, cin)
        self.specialite = specialite
        self.salaire = salaire
        self.liste_cours = liste_cours
    
    def ajouter_cours(self, cours):
        if cours not in self.liste_cours:
            self.liste_cours.append(cours)
            print(f"Le cours de {cours} est ajouté dans la liste de cours")
        else:
            print(f"Le cours de {cours} existe déjà dans la liste de cours")

    def role(self):
        return "Formateur"
    
    def __str__(self):
        return f"{self.role()} : {super().__str__()} \nSpécialité : {self.specialite} \nSalaire : {self.salaire} \nListe de cours: {self.liste_cours}"

class CentreFormation:

    def __init__(self, nom, adresse):
        self.nom = nom
        self.adresse = adresse
        self.liste_formateurs = []
        self.liste_etudiants = []

    def ajouter_formateur(self, formateur):
        if formateur not in self.liste_formateurs:
            self.liste_formateurs.append(formateur)
            print(f"{formateur.prenom} est ajouté dans la liste des formateurs")
        else:
            print(f"{formateur.prenom} est déjà dans la liste de formateurs")

    def ajouter_etudiant(self, etudiant):
        if etudiant not in self.liste_etudiants:
            self.liste_etudiants.append(etudiant)
            print(f"{etudiant.prenom} est ajouté dans la liste des étudiants")
        else:
            print(f"{etudiant.prenom} est déjà dans la liste des étudiants")

    def afficher_formateurs(self):
        if self.liste_formateurs == []:
            print("Aucun formateur disponible!")
        else:
            print("Les formateurs sont:")
            for formateur in self.liste_formateurs:
                print(formateur)
                print("______________________________________________")

    def afficher_etudiants(self):
        if self.liste_etudiants == []:
            print("Aucun étudiant disponible!")
        else:
            print("Les étudiants sont:")
            for etudiant in self.liste_etudiants:
                print(etudiant)
                print("___________________________________________________________")

    def chercher_etudiant(self, code_permanent):
        trouver = False
        for etudiant in self.liste_etudiants:
            if etudiant.code_permanent == code_permanent:
                trouver = True
                prenom = etudiant.prenom
        
        if trouver == True:
            print(f"Le code permanent correspond à {prenom}")
        else:
            print("Le code permanent ne correspond à aucun étudiant")

    def supprimer_etudiant(self, code_permanent):
        trouver = False
        for etudiant in self.liste_etudiants:
            if etudiant.code_permanent == code_permanent:
                trouver = True
                etudiantTrouver = etudiant
        
        if trouver == True:
            self.liste_etudiants.remove(etudiantTrouver)
            print(f"{etudiantTrouver.prenom} a été supprimé dans la liste des étudiants")
        else:
            print("Impossible de supprimer car le code permanent ne correspond à aucun étudiant ")

# instances de formateur
ali = Formateur("Diop", "Ali", "123", "Python", 800000, ["Python", "Django"])
aminata = Formateur("Ndiaye", "Aminita", "124", "Réseaux", 900000, ["Cisco", "Sécurité"])

# étudiants
fatou = Etudiant("Ngom", "Fatou", "125", 900, "12/06/2026", ["Python", "Django"])
issa  = Etudiant("Faye", "Issa", "167", 901, "20/09/2026", ["Cisco"])
mariama = Etudiant("Diallo", "Mariama", "125", 801, "17/07/2026", ["Python", "Sécurité"])

#centre
centre = CentreFormation("Centre Numérique Dakar", "Dakar")


#ajout formateurs
centre.ajouter_formateur(ali)
centre.ajouter_formateur(aminata)

#ajout étudiants
centre.ajouter_etudiant(fatou)
centre.ajouter_etudiant(issa)
centre.ajouter_etudiant(mariama)

#affichage 
centre.afficher_formateurs()
centre.afficher_etudiants()

# suppression 
centre.supprimer_etudiant(801)

#réaffiche la liste des étudiants
centre.afficher_etudiants()
