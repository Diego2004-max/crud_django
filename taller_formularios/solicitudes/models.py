from django.db import models 

class Solicitud(models.Model): 
    nombre_solicitante = models.CharField(max_length=150) 
    documento = models.CharField(max_length=20) 
    correo = models.EmailField() 
    telefono = models.CharField(max_length=15) 
    tipo_solicitud = models.CharField( max_length=50, 
    choices=[("Académica","Académica"), ("Administrativa","Administra tiva"), ("Técnica","Técnica"), ("Otra","Otra")] )
    asunto = models.CharField(max_length=100)     
    descripcion = models.TextField()     
    fecha = models.DateField(auto_now_add=True)     
    archivo = models.FileField(upload_to="adjuntos/", blank=True, null=True)      
    
    def __str__(self):        
        return f"{self.nombre_solicitante} - {self.tipo_solicitud}" 