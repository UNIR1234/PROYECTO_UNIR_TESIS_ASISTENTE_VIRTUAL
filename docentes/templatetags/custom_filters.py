from django import template
register = template.Library()
# Ejemplo: filtro que devuelve el valor de un diccionario por clave
@register.filter
def get_item(dictionary, key):
    return dictionary.get(key)