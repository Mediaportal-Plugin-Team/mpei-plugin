#!/usr/bin/env python3
"""Structural verification of an MPE1 package."""

import argparse
import pathlib
import sys
import xml.etree.ElementTree as ET
import zipfile


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("package")
    args = parser.parse_args()
    package = pathlib.Path(args.package)
    errors = []
    with zipfile.ZipFile(package) as archive:
        names = set(archive.namelist())
        if "MediaPortalExtension.xml" not in names:
            print("missing MediaPortalExtension.xml")
            return 1
        root = ET.fromstring(archive.read("MediaPortalExtension.xml"))
        platform = root.findtext(".//PlatformCompatibility")
        if platform != "AnyCPU":
            errors.append("PlatformCompatibility is %r, expected AnyCPU" % platform)
        dependency = root.find(".//Dependencies/Items/DependencyItem")
        if dependency is None or dependency.findtext("Type") != "MediaPortal":
            errors.append("missing MediaPortal dependency")
        else:
            major = dependency.findtext("./MinVersion/Major")
            minor = dependency.findtext("./MinVersion/Minor")
            if (major, minor) != ("1", "39"):
                errors.append("unexpected minimum version %s.%s" % (major, minor))
        sections = root.findall(".//Sections/Items/SectionItem")
        if not sections:
            errors.append("no <Sections> items (installer wizard would be empty)")
        groups = root.findall(".//Groups/Items/GroupItem/Files/Items/FileItem")
        unique = root.findall(".//UniqueFileList/Items/FileItem")
        if not groups:
            errors.append("no file items")
        if len(groups) != len(unique):
            errors.append("UniqueFileList has %d items, group has %d" % (len(unique), len(groups)))
        for item in groups:
            zip_name = item.findtext("ZipFileName")
            destination = item.findtext("DestinationFilename")
            if not zip_name or not destination:
                errors.append("incomplete file item")
                continue
            if zip_name.replace("\\", "/") not in names:
                errors.append("missing payload %s" % zip_name)
        print("package:", package.name)
        print("files:", len(groups), "unique:", len(unique))
        print("platform:", platform)
        print("payload entries:", len(names) - 1)
        if errors:
            for error in errors:
                print("ERROR:", error)
            return 1
        print("OK")
        return 0


if __name__ == "__main__":
    sys.exit(main())
