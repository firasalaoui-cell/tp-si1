from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Commande
from .forms import CommandeForm

# Fonction du TP4 (pour afficher la liste complète des produits)
def afficher_produits(request):
    produits = Product.objects.all()
    return render(request, "index.html", {"products": produits})

# Fonction du TP5 + Bonus (pour la recherche)
def rechercher_produits(request):
    produits = None
    message = None
    niveau = None

    if request.method == "GET":
        query = request.GET.get('search')
        if query:

            produits = Product.objects.filter(prd_name__icontains=query)

            if not produits.exists():

                message = "Recherche niveau 1 - Aucun produit n'a été trouvé !"
                produits = Product.objects.filter(ingredients__ing_name__icontains=query)
                if produits.exists():
                    niveau = "Résultat de recherche niveau 2 (cet ingrédient se trouve dans ces produits) :"

    return render(request, 'search.html', {
        'products': produits,
        'message': message,
        'niveau': niveau
    })

# Fonction du TP6 (formulaire d'insertion d'une commande)
def commander_prd(request):
    if request.method == 'POST':
        form = CommandeForm(request.POST)
        if form.is_valid():
            form.save()
            form = CommandeForm()  # formulaire vierge pour une nouvelle saisie
            mssg = "Commande envoyée, vous pouvez en saisir une autre"
            # return redirect("listing")  # redirection éventuelle vers une autre page
            return render(request, "commande.html", {"form": form, "message": mssg})
        else:
            mssg = "Formulaire invalide, vérifiez les champs"
            return render(request, "commande.html", {"form": form, "message": mssg})
    else:
        form = CommandeForm()  # instance de formulaire vierge
        mssg = "Veuillez remplir tous les champs !"
        return render(request, "commande.html", {"form": form, "message": mssg})




def afficher_cmd(request):
    cmds = Commande.objects.all()
    return render(request, "CmdList.html", {"commandes": cmds})


def edit_cmd(request, pk):
    cmd = get_object_or_404(Commande, id=pk)  # récupérer l'instance correspondante
    if request.method == 'POST':
        form = CommandeForm(request.POST, instance=cmd)  # met à jour l'instance existante
        if form.is_valid():
            form.save()
            return redirect("CmdList")  # retour à la liste des commandes
    else:
        form = CommandeForm(instance=cmd)  # formulaire pré-rempli (GET)
    return render(request, 'CmdEdit.html', {"form": form})


def delete_cmd(request, pk):
    cmd = get_object_or_404(Commande, id=pk)
    if request.method == 'POST':
        cmd.delete()
        return redirect("CmdList")
    return render(request, 'CmdDelete.html', {"cmd": cmd})