 
from geographiclib.geodesic import Geodesic # For geodesic distance
from pysimplesoap.server import SoapDispatcher, SOAPHandler
from http.server import HTTPServer
from urllib.parse import urlparse, parse_qs
import math 

# Soap dispatcher
dispatcher = SoapDispatcher(
    name='CNP11Service',  
     location='http://127.0.0.1:8000/',  
     action='http://127.0.0.1:8000/',  
    namespace='http://example.com/geopoint.wsdl',  
    trace=True,  
    ns=True
)

# Computational function
def TrianglePerimeter(lat1, lon1, lat2, lon2, lat3, lon3):
    D1 = Geodesic.WGS84.Inverse(lat1, lon1, lat2, lon2)['s12']
    D2 = Geodesic.WGS84.Inverse(lat1, lon1, lat3, lon3)['s12']
    D3 = Geodesic.WGS84.Inverse(lat2, lon2, lat3, lon3)['s12']
    P = D1 + D2 + D3
    return P

# Registering the function to dispatcher
dispatcher.register_function(
    name='TrianglePerimeter',
    fn=TrianglePerimeter,
    returns={'P': float}, 
    args={'lat1': float, 'lon1': float, 'lat2': float, 'lon2': float, 'lat3': float, 'lon3': float} 
)

# Introducing GET and POST methods and their properties
class SOAPRequestHandler(SOAPHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path.strip('/')
        query_params = parse_qs(parsed_path.query)

        if path == '' and ('wsdl' in query_params or not query_params):
            wsdl_xml = dispatcher.wsdl()
            self.send_response(200)
            self.send_header('Content-type', 'text/xml; charset=utf-8')
            self.send_header('Content-Length', len(wsdl_xml))
            self.end_headers()
            self.wfile.write(wsdl_xml)
            return

        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        data_bytes = self.rfile.read(int(self.headers['content-length']))
        data = data_bytes.decode('utf-8')
        response = dispatcher.dispatch(data)
        self.send_response(200)
        self.send_header('Content-type', 'text/xml; charset=utf-8')
        self.end_headers()
        self.wfile.write(response)

# Introducing the whole script to local host and a desired port
if __name__ == '__main__':
    httpd = HTTPServer(('127.0.0.1', 8000), SOAPRequestHandler)
    print("The GeoPoint SOAP service was running on http://127.0.0.1:8000/.")
    print("For WSDL, go to http://127.0.0.1:8000/?wsdl.")
    httpd.serve_forever()
    





