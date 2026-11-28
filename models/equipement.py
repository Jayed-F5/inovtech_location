from odoo import models, fields

class Equipement(models.Model):
    _name = 'location.equipement'
    _description = 'Équipement de location'

    name = fields.Char(string='Nom', required=True)
    product_id = fields.Many2one('product.product', string='Produit')
    prix_jour = fields.Float(string='Prix par jour')
    etat = fields.Selection([
        ('disponible', 'Disponible'),
        ('reserve', 'Réservé'),
        ('loue', 'Loué'),
        ('maintenance', 'En maintenance'),
    ], string='État', default='disponible')