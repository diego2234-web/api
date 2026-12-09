# main.py
from datos.conexion import obtener_conexion

if __name__ == "__main__":
    conn = obtener_conexion()
    print("Conectado:", conn.is_connected())
    conn.close()


    #print(f/n{respuesta.status_code})
    #print(f/n{respuesta.headerss})
    #print(f/n{respuesta.content})
    #print(f/n{respuesta.json()})


    #trabajar con url
    #url_post
    #from auxiliares import menu_principal, menu_posts, menu_comments, menu_albums, menu_photos, menu_todos, menu_usuer
    #def cargar_menu_principal():
    #print('comunicacion con api')
    #nombre_app
    #crear_menu api y crear menu.py
    #def cargar_menu_principal(:)
    #print(nombre_app)
    #print(f'{'='*len(nombre_app)}\n)
    #for numero,opcion in menu_principal.items():
    #print(f'{numero}{opcion})

    #opcion_principal = input(f'seleciones su opcion)