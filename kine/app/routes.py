# ============================================
# 📄 app/routes.py
# ============================================
from flask import Blueprint, render_template, request, flash, redirect, url_for
from config import Config

bp = Blueprint('main', __name__)

# Données des praticiens (à terme, mettre en BDD)
PRATICIENS = [
    {
        'id': 1,
        'nom': 'Sophie Martin',
        'titre': 'Kinésiologue Certifiée',
        'specialites': ['Kinésiologie éducative', 'Gestion du stress', 'Troubles de l\'apprentissage'],
        'diplomes': ['Diplôme EKMA', 'Formation Brain Gym'],
        'experience': '12 ans d\'expérience',
        'photo': 'praticien1.jpg',
        'description': 'Passionnée par l\'accompagnement des enfants et adultes dans leur développement personnel.'
    },
    {
        'id': 2,
        'nom': 'Jean Dubois',
        'titre': 'Kinésiologue Spécialisé',
        'specialites': ['Kinésiologie sportive', 'Douleurs chroniques', 'Performances physiques'],
        'diplomes': ['Certificat SNK', 'Touch for Health'],
        'experience': '8 ans d\'expérience',
        'photo': 'praticien2.jpg',
        'description': 'Spécialisé dans l\'accompagnement des sportifs et la gestion des douleurs musculaires.'
    }
]


@bp.route('/')
def index():
    """Page d'accueil"""
    return render_template('index.html',
                           praticiens=PRATICIENS[:2],  # Afficher 2 praticiens en avant
                           config=Config)


@bp.route('/centre')
def centre():
    """Page présentation du centre"""
    return render_template('centre.html', config=Config)


@bp.route('/praticiens')
def praticiens():
    """Page liste des praticiens"""
    return render_template('praticiens.html',
                           praticiens=PRATICIENS,
                           config=Config)


@bp.route('/praticien/<int:praticien_id>')
def praticien_detail(praticien_id):
    """Page détail d'un praticien"""
    praticien = next((p for p in PRATICIENS if p['id'] == praticien_id), None)
    if not praticien:
        flash('Praticien non trouvé', 'error')
        return redirect(url_for('main.praticiens'))
    return render_template('praticien_detail.html',
                           praticien=praticien,
                           config=Config)


@bp.route('/contact', methods=['GET', 'POST'])
def contact():
    """Page contact avec formulaire"""
    if request.method == 'POST':
        nom = request.form.get('nom')
        email = request.form.get('email')
        telephone = request.form.get('telephone')
        message = request.form.get('message')

        # Validation basique
        if not all([nom, email, message]):
            flash('Veuillez remplir tous les champs obligatoires', 'error')
        else:
            # TODO: Implémenter l'envoi d'email réel
            # Pour l'instant, juste un message de succès
            flash(f'Merci {nom} ! Votre message a été envoyé. Nous vous répondrons dans les plus brefs délais.',
                  'success')
            return redirect(url_for('main.contact'))

    return render_template('contact.html', config=Config)