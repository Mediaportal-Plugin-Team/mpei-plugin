#!/usr/bin/env python3
"""Build a MediaPortal MPE1 package from a small JSON description.

The package layout follows the format produced by MpeCore's PackageClass:
a MediaPortalExtension.xml plus one hashed payload entry per file.
"""

import argparse
import hashlib
import json
import pathlib
import uuid
import zipfile
from xml.sax.saxutils import escape

NAMESPACE = uuid.UUID("6ba7b811-9dad-11d1-80b4-00c04fd430c8")


def file_entry(package_id, item, repo_root):
    install_type = item.get("type", "CopyFile")
    destination = item["dest"]
    local = pathlib.Path(item["local"])
    if not local.is_absolute():
        local = repo_root / local
    guid = uuid.uuid5(NAMESPACE, package_id + "|" + install_type + "|" + destination)
    zip_name = "Installer{%s}\\{%s}-%s" % (install_type, guid, local.name)
    return {
        "install_type": install_type,
        "param": item.get("param", ""),
        "update": item.get("update", "AlwaysOverwrite"),
        "local": local,
        "zip_name": zip_name,
        "destination": destination,
    }


def xml_entry(entry):
    return (
        '            <FileItem InstallType="%s" SystemFile="false" Modified="false">\n'
        "              <Param1>%s</Param1>\n"
        "              <UpdateOption>%s</UpdateOption>\n"
        "              <LocalFileName>%s</LocalFileName>\n"
        "              <ZipFileName>%s</ZipFileName>\n"
        "              <DestinationFilename>%s</DestinationFilename>\n"
        "            </FileItem>\n"
        % (
            entry["install_type"],
            escape(str(entry["param"])),
            entry["update"],
            escape(str(entry["local"])),
            escape(entry["zip_name"]),
            escape(entry["destination"]),
        )
    )


def build(config_path, output_path):
    config_file = pathlib.Path(config_path).resolve()
    config = json.loads(config_file.read_text(encoding="utf-8"))
    repo_root = config_file.parent.parent
    package_id = config["id"]
    entries = [file_entry(package_id, item, repo_root) for item in config["files"]]
    entries_xml = "".join(xml_entry(entry) for entry in entries)
    # <Sections> ist Pflicht: ohne Wizard-Seiten schliesst der Installer nach "Ja"
    # ohne Fehlermeldung und kopiert nichts. Vorlage aus einem bewaehrten Paket.
    sections_donor = repo_root / "tools" / "sections.xml"
    if sections_donor.exists():
        sections_xml = sections_donor.read_text(encoding="utf-8").strip()
        # Vorlage kann den <Sections>-Rahmen mitbringen — hier nur den Inhalt einsetzen
        if sections_xml.startswith("<Sections>"):
            sections_xml = sections_xml[len("<Sections>"):].strip()
        if sections_xml.endswith("</Sections>"):
            sections_xml = sections_xml[:-len("</Sections>")].strip()
    else:
        raise SystemExit("missing required sections template: %s" % sections_donor)
    version = config["version"]
    homepage = config["homepage"]

    manifest = """<?xml version="1.0" encoding="utf-8"?>
<PackageClass xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema">
  <Version>2.0</Version>
  <Groups>
    <Items>
      <GroupItem Name="Default">
        <DisplayName>Default</DisplayName>
        <DefaulChecked>true</DefaulChecked>
        <Description>Default</Description>
        <Files>
          <Items>
%s          </Items>
        </Files>
      </GroupItem>
    </Items>
  </Groups>
  <Sections>
%s
  </Sections>
  <Dependencies>
    <Items>
      <DependencyItem>
        <Type>MediaPortal</Type>
        <Id />
        <MinVersion><Major>1</Major><Minor>39</Minor><Build>0</Build><Revision>0</Revision></MinVersion>
        <MaxVersion><Major>1</Major><Minor>99</Minor><Build>0</Build><Revision>0</Revision></MaxVersion>
        <WarnOnly>false</WarnOnly>
        <Message>requires MediaPortal 1.39 or higher.</Message>
        <Name>MediaPortal</Name>
        <Condition>None</Condition>
      </DependencyItem>
    </Items>
  </Dependencies>
  <PluginDependencies>
    <Items />
  </PluginDependencies>
  <GeneralInfo>
    <Name>%s</Name>
    <Id>%s</Id>
    <Author>%s</Author>
    <HomePage>%s</HomePage>
    <ForumPage>%s</ForumPage>
    <UpdateUrl />
    <Version>
      <Major>%d</Major>
      <Minor>%d</Minor>
      <Build>%d</Build>
      <Revision>%d</Revision>
    </Version>
    <ExtensionDescription>%s</ExtensionDescription>
    <VersionDescription />
    <DevelopmentStatus>Stable</DevelopmentStatus>
    <OnlineLocation>%s</OnlineLocation>
    <ReleaseDate>%s</ReleaseDate>
    <Tags />
    <PlatformCompatibility>AnyCPU</PlatformCompatibility>
    <Location />
    <Params>
      <Items>
        <SectionParam Name="Force to uninstall on update">
          <Value>no</Value>
          <ValueType>Bool</ValueType>
          <Description>Show dialog and force to uninstall previous version when updating an extension.</Description>
        </SectionParam>
      </Items>
    </Params>
  </GeneralInfo>
  <UniqueFileList>
    <Items>
%s    </Items>
  </UniqueFileList>
  <ProjectSettings>
    <FolderGroups />
  </ProjectSettings>
  <IsSkin>false</IsSkin>
</PackageClass>
""" % (
        entries_xml,
        sections_xml,
        config["name"],
        package_id,
        config.get("author", "gheitmann"),
        homepage,
        config.get("forum_page", homepage),
        version[0],
        version[1],
        version[2],
        version[3],
        config["description"],
        homepage,
        config.get("release_date", "2026-12-06T00:00:00"),
        entries_xml,
    )

    output_path = pathlib.Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("MediaPortalExtension.xml", manifest.encode("utf-8"))
        for entry in entries:
            archive.write(str(entry["local"]), entry["zip_name"].replace("\\", "/"))

    digest = hashlib.sha256(output_path.read_bytes()).hexdigest()
    output_path.with_suffix(".mpe1.sha256").write_text(
        "%s  %s\n" % (digest, output_path.name), encoding="utf-8"
    )
    print("wrote", output_path, output_path.stat().st_size, "bytes")
    print("sha256", digest)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    build(args.config, args.output)


if __name__ == "__main__":
    main()
