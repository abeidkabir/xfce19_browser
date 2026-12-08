# example of URL : http://example.com/index.html
# http : scheme
# example.com: host
# index.html: path
import socket
import sys


class URL:
    def __init__(self, url):
        #url destructure
        self.scheme, url = url.split("://", 1)
        assert self.scheme == "http"

        if "/" not in url:
            url = url + "/"
        self.host , url = url.split("/", 1)
        self.path = "/" + url

    #socket creation and connection with path request
    def request(self):
        s = socket.socket(
            family = socket.AF_INET,
            type = socket.SOCK_STREAM,
            proto = socket.IPPROTO_TCP
        )

        s.connect((self.host, 80))

        # request to the server
        request = "GET {} HTTP/1.0\r\n".format(self.path)
        request += "Host: {} \r\n".format(self.host)
        request += "\r\n"
        s.send(request.encode("utf8"))

        # response from the server
        response = s.makefile("r", encoding="utf8", newline="\r\n")
        statusline = response.readline()
        version , status , explanation = statusline.split(" ", 2)
        
        response_headers = {}
        while True:
            line = response.readline()
            if line == "\r\n" : break
            header , value = line.split(":", 1)
            response_headers[header.casefold()] = value.strip()

        assert "transfer-encoding" not in response_headers
        assert "content-encoding" not in response_headers

        content =  response.read()
        s.close()

        return content;



# printing html text content and display it
def show(body):
    in_tag = False
    for i in body:
        if i == "<":
            in_tag = True
        elif i == ">":
            in_tag = False
        elif not in_tag:
            print(i, end="")


# load the html
def load(url):
    body = url.request()
    show(body)

# main
if __name__ == "__main__":
    load(URL(sys.argv[1]))



