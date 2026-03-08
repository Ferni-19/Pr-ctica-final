

tipo_cambio_eur_a_mxn = 40
tipo_cambio_usd_a_mxn = 37

tipo_conversion = input("Ingrese la moneda de origen a la conversión (EUR/USD): ")

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversión a EUR a MXN es:", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversión a USD a MXN es:", resultado)
else:
    print("Tipo de conversión no válido")