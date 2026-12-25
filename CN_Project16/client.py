
from pysimplesoap.client import SoapClient

client = SoapClient(wsdl=" http://127.0.0.1:8000/?wsdl", trace=True)
O = client.TrianglePerimeter(lat1=0.0, lon1=0.0, lat2=0.0, lon2=1.0, lat3=1.0, lon3=0.0)
print(O)


 
