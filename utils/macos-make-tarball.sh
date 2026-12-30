#!/bin/bash
# Make a macOS binary package from a package installation directory:
# .tar.xz for R 4.7 and later, .tgz for R 4.6 and earlier.
#
# Usage: macos-make-tarball.sh <pkg-dirpath> <pkg-type>

set -e  # Exit as soon as a command fails

print_usage()
{
    echo "Usage: $0 <pkg-dirpath> <pkg-type>"
    exit 2
}

if [ "x$2" == "x" ] || [ "x$3" != "x" ]; then
    print_usage
fi

pkgsrctree="$1"
pkg_type="$2"

CHOWNROOTADMIN=`dirname "$0"`/chown-rootadmin
if [ ! -f "$CHOWNROOTADMIN" ]; then
    echo "Installation problem: install chown-rootadmin first:"
    echo "  cd" `dirname "$0"`
    echo "  gcc chown-rootadmin.c -o chown-rootadmin"
    echo "  sudo chown root:admin chown-rootadmin"
    echo "  sudo chmod 4750 chown-rootadmin"
    exit 1
fi

# Read the package name and version from DESCRIPTION
desc_file="$pkgsrctree/DESCRIPTION"
DESCFIELD_PARSER="^.*:[[:space:]]*([^[:space:]]+)[[:space:]]*$"
line=`grep -E "^Package:" "$desc_file"`
pkgname=`echo $line | sed -E "s/$DESCFIELD_PARSER/\1/"`
line=`grep -E "^Version:" "$desc_file"`
pkgversion=`echo $line | sed -E "s/$DESCFIELD_PARSER/\1/"`

case "$pkg_type" in
    mac.binary*)       # R 4.6 and earlier
        tarball="${pkgname}_${pkgversion}.tgz"
        compress_flag="z"   # gzip
        ;;
    macos.binary.*)    # R 4.7 and later
        build="${pkg_type##*.}"   # text after the last dot, e.g. arm64
        tarball="${pkgname}_${pkgversion}_R_macos-${build}.tar.xz"
        compress_flag="J"   # xz
        ;;
    *)
        echo "ERROR: unknown package type: $pkg_type" >&2
        exit 1
        ;;
esac

chmod -R ug+w "$pkgsrctree"
"$CHOWNROOTADMIN" "$pkgsrctree"  # Change the ownership to root:admin

tar "${compress_flag}cf" "$tarball" -C "$pkgsrctree/.." "$pkgname"
