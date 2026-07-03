# GitBook redirects reset

Subir en este orden:

1. Primero todos los CSV de `01-delete-known-live` para borrar redirects live antiguos conocidos.
2. Despues todos los CSV de `02-upload-final-live` para dejar solo el set final limpio.

Segun la documentacion de GitBook, un CSV con `destination` vacio e `intent=live` elimina redirects live existentes para ese `source`. El import es upsert, asi que subir solo CSVs nuevos no borra rutas antiguas.
