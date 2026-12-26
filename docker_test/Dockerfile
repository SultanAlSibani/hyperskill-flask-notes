FROM ubuntu:26.04

LABEL author=HyperUser

ARG GREETING
RUN echo $GREETING World! > /tmp/demo.txt

ENTRYPOINT ["cat", "/tmp/demo.txt"]