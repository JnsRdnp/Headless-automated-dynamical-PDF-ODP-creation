Verify Docker works:

docker run hello-world



Verify Docker works:

docker run hello-world


--- 

docker run -it --rm \
  -v ~/docker-libreoffice/output:/app/output \
  -v ~/docker-libreoffice/templates:/app/templates \
  -v ~/docker-libreoffice/scripts:/app/scripts \
  libreoffice-uno


        in docker run libreoffice headles 
            libreoffice --headless --nologo --norestore --accept="socket,host=0.0.0.0,port=2002;urp;" &


        run the python script inside docker 
           python3 /app/scripts/test_uno.py
