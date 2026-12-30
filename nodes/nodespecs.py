### allnodes['nebbiolo1'] is a dict with 5 keys: 'OS', 'Arch', 'Platform',
### 'pkgType', and 'encoding'. The value in each key-value pair must be
### a string.
### 'pkgType' is the native package type for the node (must be one of "source",
### "win.binary", "win64.binary", "mac.binary", "mac.binary.leopard",
### or "mac.binary.mavericks").
### 'encoding' must be an encoding accepted by Python function
### codecs.getdecoder() (test it from python with e.g.
### codecs.getdecoder('utf_8') or codecs.getdecoder('iso8859'))

# FIXME - parameterize this as much as possible
# OS version, etc.. can be obtained programmatically

allnodes = {
    ## Non-building central nodes on Jetstream2.
    'bbscentral1': {'OS'      : "Linux (Ubuntu 22.04.4 LTS)",
                    'Arch'    : "x86_64",
                    'Platform': "x86_64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf_8"},
    'bbscentral2': {'OS'      : "Linux (Ubuntu 22.04.4 LTS)",
                    'Arch'    : "x86_64",
                    'Platform': "x86_64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf_8"},
    ## Internal build nodes.
    'nebbiolo1':   {'OS'      : "Linux (Ubuntu 26.04.1 LTS)",
                    'Arch'    : "x86_64",
                    'Platform': "x86_64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf_8"},
    'nebbiolo2':   {'OS'      : "Linux (Ubuntu 24.04.4 LTS)",
                    'Arch'    : "x86_64",
                    'Platform': "x86_64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf_8"},
    'teran3':      {'OS'      : "Linux (Ubuntu 26.04.1 LTS)",
                    'Arch'    : "x86_64",
                    'Platform': "x86_64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf_8"},
    'teran4':      {'OS'      : "Linux (Ubuntu 26.04.1 LTS)",
                    'Arch'    : "x86_64",
                    'Platform': "x86_64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf_8"},
    'biocgpu':     {'OS'      : "Linux (Ubuntu 24.04.3 LTS)",
                    'Arch'    : "x86_64",
                    'Platform': "x86_64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf_8"},
    'kakapo1':     {'OS'      : "Linux (Ubuntu 24.04.3 LTS)",
                    'Arch'    : "x86_64",
                    'Platform': "x86_64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf_8"},
    'amarone':     {'OS'      : "Linux (Ubuntu 24.04.4 LTS)",
                    'Arch'    : "x86_64",
                    'Platform': "x86_64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf_8"},
    'kjohnson3':   {'OS'      : "macOS 26.3.1 Tahoe",
                    'Arch'    : "arm64",
                    'Platform': "arm64-apple-darwin25.3.0",
                    'pkgType' : "macos.binary.arm64",
                    'encoding': "utf-8"},
    'lconway':     {'OS'      : "macOS 12.7.6 Monterey",
                    'Arch'    : "x86_64",
                    'Platform': "x86_64-apple-darwin21.6.0",
                    'pkgType' : "mac.binary.big-sur-x86_64",
                    'encoding': "utf-8"},
    ## External nodes.
    'kunpeng2':    {'OS'      : "Linux (openEuler 24.03 LTS)",
                    'Arch'    : "aarch64",
                    'Platform': "aarch64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf-8",
                    'displayOnHTMLReport': "See Martin Grigorov's <a target=\"_blank\" href=\"https://bioconductor.github.io/biocblog/posts/2023-06-09-debug-linux-arm64-on-docker/\">blog post</a> for how to debug Linux ARM64 related issues on a x86_64 host."},
    'taishan':     {'OS'      : "Linux (openEuler 24.03 LTS)",
                    'Arch'    : "aarch64",
                    'Platform': "aarch64-linux-gnu",
                    'pkgType' : "source",
                    'encoding': "utf-8",
                    'displayOnHTMLReport': "See Martin Grigorov's <a target=\"_blank\" href=\"https://bioconductor.github.io/biocblog/posts/2023-06-09-debug-linux-arm64-on-docker/\">blog post</a> for how to debug Linux ARM64 related issues on a x86_64 host."}
}

