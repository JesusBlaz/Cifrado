#!/usr/bin/env python3

class CifradoCesar:
    def __init__(self, desplazamiento, texto):
        self.desplazamiento = desplazamiento
        self.texto = texto
        self._abecedario = [chr(letra) for letra in range(ord('a'), ord('z') + 1 )]
        self.texto_cifrado = ''
        self.texto_descifrado = ''
        self.validate()

    def validate(self):
        """
        Validar los valores de entrada:
        """
        if not isinstance(self.desplazamiento, int):
            raise ValueError("El desplazamiento debe ser un número entero.")
        
        if self.desplazamiento < 0:
            raise ValueError("El desplazamiento no puede ser negativo.")
        
        if not isinstance(self.texto, str):
            raise ValueError("El texto debe ser una cadena de caracteres.")
        
    def _get_abecedario(self):
        return self._abecedario
    
    def _operacion(self, texto, desplazamiento):
        nuevo_texto = ''
        for letra in texto:
            if letra.isalpha():  # Solo ciframos letras
                # Determinar si la letra es mayúscula o minúscula
                abecedario = self._get_abecedario()
                is_upper = letra.isupper()
                letra = letra.lower()

                num_letra = abecedario.index(letra)
                nuevo_num_letra = (num_letra + desplazamiento) % 26
                nueva_letra = abecedario[nuevo_num_letra]
                if is_upper:
                    nueva_letra = nueva_letra.upper()
                nuevo_texto += nueva_letra
            else:
                nuevo_texto += letra  # Los caracteres no alfabéticos se dejan igual
        return nuevo_texto
    
    def cifrar(self):
        if not self.texto_cifrado:
            self.texto_cifrado = self._operacion(self.texto, self.desplazamiento)
        return self.texto_cifrado
    
    def descifrar(self):
        if not self.texto_descifrado:
            self.texto_descifrado = self._operacion(self.texto_cifrado, -self.desplazamiento)
        return self.texto_descifrado


# Ejemplo de uso
try:
    cesar = CifradoCesar(2, "Hola Mundo!")
    print(cesar.cifrar())   
    print(cesar.descifrar())  
except ValueError as e:
    print(f"Hay un error: {e}")

