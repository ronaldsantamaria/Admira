# Admira

Aplicacion de Prueba Tecnica.

# Crear Ambiente Virtual Pyenv

python -m venv .venv

# Activar ambiente virtual

.venv\Scripts\activate

# Ejecutar FastAPI

uvicorn main:app --reload

# Pre-Requisitos Yarn 
# Instalar desde el ambiente Virtual de YARN

Instalar Node.js y Yarn Package Manager
npm install -g yarn 

# Comandos Yarn
  yarn start
    Starts the development server.

  yarn build
    Bundles the app into static files for production.

  yarn test
    Starts the test runner.
    

  yarn eject
    Removes this tool and copies build dependencies, configuration files
    and scripts into the app directory. If you do this, you can’t go back!

We suggest that you begin by typing:

  cd frontend
  yarn start

# Ejecutar tanto el Backend como el FrontEnd
# Se configuro packcage.json para ejecutar en paralelo de los proyectos.

yarn dev:api    # Solo FastAPI
yarn dev:web    # Solo React  
yarn dev        # Ambos a la vez