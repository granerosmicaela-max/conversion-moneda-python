#Paso1: Definir el valor actual del Euro y Dólar con respecto al Peso Mexicano

tipo_cambio_eur_a_mxm = 23.70
tipo_cambio_usd_a_mxm = 20.75

#Paso 2: Solicitar al usuario el tipo de conversion (euro a Mex o Dólar a Mex)
 
tipo_conversion = input("Ingrese la moneda origen para la conversión (EUR/USD): ")

#Paso3: Solicitar al usuario del monto a convertir

monto_a_convertir = float(input("Ingrese el monto a convertir:  "))

#Paso 4:Realizar la conversión utilizando el tipo de cambio correspondiente

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxm
    print("El resultado de la conversión de EUR a MXM es: ", resultado)
    
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxm
    print("El resultado de la conversión de USD a MXM es: ", resultado)

else:
    print("Tipo de conversión no válida")

