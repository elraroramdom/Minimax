import random #importamos la libreria random que vamos a utilizar mas adelante

def validar_entero_positivo():
    while True:
        try:
            numero = int(input())
            while numero <= 0:
                numero = int(input("\nPor favor ingrese un numero positivo: "))
            return numero
        except ValueError:
            print("\nPor favor ingrese un numero: ")

def ingresar_datos_juego():
    filas = 0
    columnas = 0
    #pedimos al usuario la longitud de nuestro tablero
    while True:
        print("Ingrese el tamaño de la matriz cuadrada (entre 8 y 10): ")
        filas = validar_entero_positivo()
        if filas < 8 or filas > 10 :
            print("\nPor favor ingrese numeros entre 8 y 10")
        else:
            columnas = filas
            break

    # while True:
    #     print("Ingrese el numero de columnas (entre 8 y 15): ")
    #     columnas = validar_entero_positivo()
    #     if columnas < 8 or filas > 15:
    #         print("\nPor favor ingrese numeros entre 8 y 15")
    #     else:
    #         break

    return filas, columnas

def elegir_personaje():
    while True:
        print("\nQuieres ser el Gato (1) o el Raton (2)?: ")
        eleccion = validar_entero_positivo()
        if eleccion == 1:
            return False #retorna falso si el usuario elige ser el gato
        elif eleccion == 2:
            return True #retorna true si el usuario elige ser el raton
        else:
            print("Por favor ingrese una opcion valida, 1 o 2")

#definimos una clase donde ira toda la logica del juego
class Juego:

    #atributos de instancia
    def __init__(self, filas, columnas, usuario_raton):
        #creamos una variable para que almacene el tamanho del tablero
        tamanho_tablero = filas*columnas
        self.n = tamanho_tablero
        self.filas = filas
        self.columnas = columnas
        #creamos o inicializamos el tablero que va a empezar vacio
        self.tablero = [" "for _ in range(self.n)]
        #definimos los simbolos para la meta, el gato y el raton
        self.gato = "G"
        self.raton = "R"
        self.meta = "X"
        self.usuario_raton = usuario_raton

        #creamos una lista de las posiciones posibles de nuestro tablero
        #self.posiciones_disponibles = list(range(self.n))

        #definimos las posiciones iniciales
        self.posicion_gato = (random.randint(0, self.filas - 1), random.randint(0, self.columnas - 1)) #posicion del gato

        self.posicion_raton = (random.randint(0, self.filas - 1), random.randint(0, self.columnas - 1)) #posicion del raton
        while self.posicion_gato == self.posicion_raton: #condicionamos que las posiciones no sean iguales
            self.posicion_raton = (random.randint(0, self.filas - 1), random.randint(0, self.columnas - 1))

        self.posicion_meta = (random.randint(0, self.filas - 1), random.randint(0, self.columnas - 1)) #posicion de la meta
        while self.posicion_meta == self.posicion_raton or self.posicion_meta == self.posicion_gato: #condicionamos que las posicion del raton, el gato y la meta no sean iguales
            self.posicion_meta = (random.randint(0, self.filas - 1), random.randint(0, self.columnas - 1))

        # inicializamos las posiciones iniciales en el tablero, para cada posicion convertimos la tupla en un indice entero
        indice_gato = self.posicion_gato[0] * self.columnas + self.posicion_gato[1]
        self.tablero[indice_gato] = self.gato

        indice_raton = self.posicion_raton[0] * self.columnas + self.posicion_raton[1]
        self.tablero[indice_raton] = self.raton

        indice_meta = self.posicion_meta[0] * self.columnas + self.posicion_meta[1]
        self.tablero[indice_meta] = self.meta

    #funcion para imprimir tablero al inicio
    def imprimir_tablero(self):
        #imprime el estado actual del tablero
        for i in range(0, self.n, self.columnas):
            for j in range(self.columnas):
                print(f" {self.tablero[i+j]} ", end="|")
            print("\n","-"*(self.columnas*4))

    #Calcular la distancia 
    def evaluar_distancia(self, incentivo_gato=5.0, incentivo_raton=1.0):
        #distancia entre el gato y el raton
        distancia_gato_raton = abs(self.posicion_raton[0] - self.posicion_gato[0]) + abs(self.posicion_raton[1] - self.posicion_gato[1])
        
        #distancia entre el raton y la meta
        distancia_raton_meta = abs(self.posicion_raton[0] - self.posicion_meta[0]) + abs(self.posicion_raton[1] - self.posicion_meta[1])

        #El raton quiere la mayor distancia posible con el gato y la menor a la meta, entonces
        return incentivo_gato*distancia_gato_raton - incentivo_raton*distancia_raton_meta

    #funcion para obtener los posibles movimientos del personaje (laterales)            
    def obtener_movimientos_posibles(self, posicion, personaje):
        x, y = posicion
        movimientos_laterales = [(0,1),(0,-1),(1,0),(-1,0)] #arriba(0,1) abajo(0,-1) derecha(1,0) izquierda(-1,0)
        posibles_movimientos = [] #lista para guardar los movimientos posibles

        for distancia_x, distancia_y in movimientos_laterales:
            nueva_x, nueva_y = x + distancia_x, y + distancia_y #calculamos la nueva posicion
            nueva_posicion = (nueva_x, nueva_y)
            
            if 0 <= nueva_x < self.filas and 0 <= nueva_y < self.columnas: #validamos que el movimiento sea valido y no se salga del tablero
                if personaje == self.gato:#si es el turno del gato, condicionamos que no pueda "entrar" a la meta
                    if nueva_posicion != self.posicion_meta:
                        posibles_movimientos.append((nueva_x, nueva_y))
                else:#Si es el raton, si puede
                    posibles_movimientos.append((nueva_x, nueva_y))

        return posibles_movimientos
    
    #funcion minimax
    def minimax(self, profundidad, maximizador):
        # Primero definimos las condiciones de terminacion
        if profundidad == 0 or self.verificar_ganador() != 0:
            ganador = self.verificar_ganador()
            if ganador == "Raton":
                return 999 #el raton gana
            elif ganador == "Gato":
                return -999 #el gato gana
            else:
                return self.evaluar_distancia()
            
        #logica para el maximizador raton
        if maximizador:
            mejor_valor = -999 #un valor muy pequeno para que si o si el proximo valor sea mayor
            #Iterar sobre los movimientos del raton
            for movimiento in self.obtener_movimientos_posibles(self.posicion_raton, self.raton):
                
                #guardamos la posicion original del raton antes de cambiarla
                posicion_original_raton = self.posicion_raton
                #simula el movimiento del raton
                self.posicion_raton = movimiento
            
                #llamamos a minimax de forma recursiva, para que el siguiente turno sea del minimizador
                valor = self.minimax(profundidad - 1, False)
                #Deshace el movimiento para el siguiente ciclo
                self.posicion_raton = posicion_original_raton
                #guardamos el valor de la jugada
                mejor_valor = max(mejor_valor, valor) #buscamos el maximo valor entre esos dos, porque estamos maximizando
        
            return mejor_valor
        
        #Logica para el minimizador gato
        else:
            mejor_valor = 999 #un valor muy grande para que si o si el proximo valor sea menor(para el usuario buscamos los valores menores)
            #Iterar sobre los posibles movimientos del gato
            for movimiento in self.obtener_movimientos_posibles(self.posicion_gato, self.gato):
                #guardamos la posicion original del gato antes de cambiarla
                posicion_original_gato = self.posicion_gato
                #simula el movimiento del gato
                self.posicion_gato = movimiento
                #llamamos a minimax de forma recursiva, para que el siguiente turno sea del maximizador
                valor = self.minimax(profundidad - 1, True)
                #Deshacemos el movimiento
                self.posicion_gato = posicion_original_gato 
                #guardamos el valor de la jugada
                mejor_valor = min(mejor_valor, valor) #buscamos el minimo valor entre esos dos, porque estamos minimizando

            return mejor_valor

    #funcion para que la maquina pueda encontrar el mejor movimiento
    def encontrar_mejor_movimiento(self, maximizador):
        #el mejor movimiento va a variar si la maquina es el raton o el gato
        movimientos_posibles = []
        if maximizador: #si maximizador es true queremos el mayor valor posible, por eso inicializamos mejor_valor negativo
            mejor_valor = -float('inf')
            movimientos_posibles = self.obtener_movimientos_posibles(self.posicion_raton, self.raton) #obtenemos los movimientos posibles
        else:
            mejor_valor = float('inf') #caso contratrio, inicializamos mejor_valor positivo
            movimientos_posibles = self.obtener_movimientos_posibles(self.posicion_gato, self.gato) #obtenemos los movimientos posibles
        
        mejor_movimiento = None

        #Evaluamos cada movimiento
        for movimiento in movimientos_posibles:
            #guardamos las posiciones originales para luego restaurarlas
            posicion_original_raton = self.posicion_raton
            posicion_original_gato = self.posicion_gato

            #Simulamos el movimiento
            if maximizador:
                self.posicion_raton = movimiento
            else:
                self.posicion_gato = movimiento
            
            #llamamos a minimax
            valor = self.minimax(profundidad=5, maximizador=(not maximizador))

            #restauramos las posiciones
            self.posicion_gato = posicion_original_gato
            self.posicion_raton = posicion_original_raton

            #comparamos los valores de la jugada y guardamos el mejor movimiento para retornarlo
            if maximizador:
                if valor > mejor_valor:
                    mejor_valor = valor
                    mejor_movimiento = movimiento
            
            else:
                if valor < mejor_valor:
                    mejor_valor = valor
                    mejor_movimiento = movimiento
        
        return mejor_movimiento

    #funcion para que la maquina mueva a su personaje
    def realizar_movimiento_maquina(self):
        #el movimiento es del gato o del raton, dependiendo de cual sea la maquina
        if self.usuario_raton:
            print("Turno de la maquina (Gato)")
            mejor_movimiento = self.encontrar_mejor_movimiento(maximizador=False) #maximizador false porque buscamos el menor valor posible para el gato
            self.posicion_gato = mejor_movimiento
        
        else:
            print("Turno de la maquina (Raton)")
            mejor_movimiento = self.encontrar_mejor_movimiento(maximizador=True) #maximizador true porque buscamos el mayor valor posible 
            self.posicion_raton = mejor_movimiento

        #actualizamos el tablero
        self.actualizar_tablero()
        print("La maquina se ha movido")    
        pass

    #funcion para que el usuario haga su movimiento
    def mover_jugador(self):
        movimiento_valido = False
        while not movimiento_valido:
            movimiento_ingresado = input("Ingresa tu movimiento w/a/s/d: ").lower()
            movimiento_diccionario = {"w":(-1,0), "s":(1,0), "a":(0,-1), "d":(0,1)}

            #logica del movimiento
            if movimiento_ingresado in movimiento_diccionario:
                movimiento_hecho = movimiento_diccionario[movimiento_ingresado]

                if self.usuario_raton:
                    posicion_actual = self.posicion_raton
                else:
                    posicion_actual = self.posicion_gato
                
                nueva_posicion = (posicion_actual[0]+movimiento_hecho[0],posicion_actual[1]+movimiento_hecho[1])

                if self.usuario_raton:
                    if nueva_posicion in self.obtener_movimientos_posibles(self.posicion_raton, self.raton):
                        self.posicion_raton = nueva_posicion                        
                        movimiento_valido = True
                    else:
                        print("\nPor favor ingresa un movimiento valido dentro del tablero")
                else:
                    if nueva_posicion in self.obtener_movimientos_posibles(self.posicion_gato, self.gato):
                        self.posicion_gato = nueva_posicion
                        movimiento_valido = True
                    else:
                        print("\nPor favor ingresa un movimiento valido dentro del tablero")
            else:
                print("Entrada no válida. Usa w, a, s, o d.")

        self.actualizar_tablero()
    
    #funcion que actualiza el tablero, borra e imprime las nuevas posiciones
    def actualizar_tablero(self):
        self.tablero = [" " for _ in range(self.n)]

        #convertimos las posiciones de tuplas a indices
        indice_gato = self.posicion_gato[0] * self.columnas + self.posicion_gato[1]
        indice_raton = self.posicion_raton[0] * self.columnas + self.posicion_raton[1]
        indice_meta = self.posicion_meta[0] * self.columnas + self.posicion_meta[1]

        self.tablero[indice_gato] = self.gato
        self.tablero[indice_raton] = self.raton
        self.tablero[indice_meta] = self.meta

    #funcion para verificar el ganador
    def verificar_ganador(self):
        if self.posicion_gato == self.posicion_raton:
            return "Gato"
        elif self.posicion_raton == self.posicion_meta:
            return "Raton"
        else:
            return 0 #todavia no hay un ganador

    #funcion que tiene el bucle principal del juego
    def jugar(self):
        print("EL JUEGO YA COMIENZA!")
        self.imprimir_tablero()

        while True:
            ganador = self.verificar_ganador()
            if ganador != 0:
                print("EL juego ha terminado")
                if ganador == "Raton":
                    print("El raton ha ganado")
                elif ganador == "Gato":
                    print("El gato ha ganado")
                break

            #Turno del jugador
            if self.usuario_raton: # el usuario es el raton
                print("\n ES tu turno (raton)")
                #funcion para el movimiento del jugador
                self.mover_jugador()
            
            else: #el usuario es el gato
                print("\nES tu turno(Gato)")
                self.mover_jugador()
        
            self.actualizar_tablero()
            self.imprimir_tablero()
            ganador = self.verificar_ganador()#luego del movimiento verifica si el juego termino
        
            if ganador != 0:
                print("EL juego ha terminado")
                if ganador == "Raton":
                    print("El raton ha ganado")
                elif ganador == "Gato":
                    print("El gato ha ganado")
                break

            #turno de la maquina
            self.realizar_movimiento_maquina()
            self.actualizar_tablero()
            self.imprimir_tablero()
        
#Flujo principal del programa
if __name__ == "__main__":
    filas, columnas = ingresar_datos_juego()
    usuario_raton = elegir_personaje()
    partida = Juego(filas, columnas, usuario_raton)
    partida.jugar()
    print("FIN DEL PROGRAMA")
