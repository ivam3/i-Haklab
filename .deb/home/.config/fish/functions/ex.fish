# ex - archive extractor

function ex --description "Extract common archive formats"
    if not set -q argv[1]
        echo "Usage: ex <archive>"
        return 1
    end

    set -l file $argv[1]

    if not test -f "$file"
        echo "'$file' is not a valid file"
        return 1
    end

    switch "$file"
        case '*.tar.bz2' '*.tbz2'
            tar xjf "$file"
        case '*.tar.gz' '*.tgz'
            tar xzf "$file"
        case '*.bz2'
            bunzip2 "$file"
        case '*.rar'
            unrar x "$file"
        case '*.gz'
            gunzip "$file"
        case '*.tar'
            tar xf "$file"
        case '*.zip'
            unzip "$file"
        case '*.Z'
            uncompress "$file"
        case '*.7z'
            7z x "$file"
        case '*'
            echo "'$file' cannot be extracted via ex()"
            return 1
    end
end
