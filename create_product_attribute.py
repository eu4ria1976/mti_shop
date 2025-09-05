from tokenize import group
from oscar.apps.catalogue.models import *

# Create the material attribute

material = AttributeOptionGroup.objects.create(name="material")
color = AttributeOptionGroup.objects.create(name="color")

#  Assign options to the material option group
AttributeOption.objects.create(group=material, option="Steel")
AttributeOption.objects.create(group=material, option="Aluminium")
AttributeOption.objects.create(group=material, option="Thorium")

# Assign options to the color option group
AttributeOption.objects.create(group=color, option="Red")
AttributeOption.objects.create(group=color, option="Blue")
AttributeOption.objects.create(group=color, option="Yellow")
AttributeOption.objects.create(group=color, option="White")

print("Material and Color attributes created successfully.")
