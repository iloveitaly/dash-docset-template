default: test

test:
    rm -rf tmp/test-output
    mkdir -p tmp/test-output
    uv tool run copier copy . tmp/test-output --data "docset_name=TestDocset" --data "docset_identifier=test" --defaults
    cd tmp/test-output && mise install && just build

github_setup:
    gh repo edit 
        --description "$(jq -r '.description' template-metadata.json)" 
        --homepage "$(jq -r '.homepage' template-metadata.json)" 
        --add-topic "$(jq -r '.keywords | join(",")' template-metadata.json)"
