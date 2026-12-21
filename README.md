# BOT DE DISCORD SIMPLE CON PYCORD

## Requisitos
- Docker
- Bot de Discord junto a su `token`

## Instalación
- Clona el repositorio
- Crea un .env en la raiz del proyecto con los campos `DISCORD_TOKEN` y `DEBUG_GUILD` (opcional, para desarrollo)
- Arrancar el bot con el siguiente comando:
  
  ```
  docker compose up -d --build
  ```

  ## Tratamiento de datos
  El `datos.csv` contiene las siguientes cabeceras:
  | Versión | Día de lanzamiento | Mes de lanzamiento | Año de lanzamiento | Día del directo | Mes del directo | Año del directo |
  | --- | --- | --- | --- | --- | --- | --- |

  Los datos se cargan al arrancar la aplicación, en caso de cambiar el `datos.csv` habra que realizar el siguiente comando para reiniciar el bot y actualizar los cambios:
  
  ```
  docker compose restart
  ```