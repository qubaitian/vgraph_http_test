rm -rf generated
rm -rf openapi_client
mkdir -p ./generated
wget http://localhost:9878/openapi.json -O ./generated/openapi.json
docker run --rm -v ${PWD}/generated:/local openapitools/openapi-generator-cli generate \
-i /local/openapi.json \
-g python \
-o /local
scp -r generated/openapi_client openapi_client
rm -rf ./generated 

