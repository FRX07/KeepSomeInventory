import os

from beet import Context, JsonFile


def beet_default(ctx: Context):
    """Package the data pack as a Fabric mod jar.

    Fabric automatically loads the `data/` directory of any mod jar as an
    always-on data pack, so wrapping the built pack with a `fabric.mod.json`
    is all that is needed to ship it as a Fabric mod.
    """
    version = ctx.project_version.lstrip("v")

    ctx.data.extra["fabric.mod.json"] = JsonFile(
        {
            "schemaVersion": 1,
            "id": "keepsomeinventory",
            "version": f"{version}+26.1.2",
            "name": ctx.project_name,
            "description": ctx.project_description
            or "Don't lose your equipment when dying",
            "authors": [ctx.project_author] if ctx.project_author else [],
            "contact": {
                "homepage": "https://modrinth.com/datapack/keep-some-inventory",
                "sources": "https://github.com/ps-dps/KeepSomeInventory",
            },
            "license": "MIT",
            "icon": "pack.png",
            "environment": "*",
            "depends": {
                "fabricloader": ">=0.16.0",
                "minecraft": "~26.1",
                # Fabric API's resource-loader is what makes the bundled data
                # pack load automatically; without it the mod does nothing.
                "fabric-resource-loader-v0": "*",
            },
        }
    )

    yield

    # Set the description directly so we don't reset the configured pack formats
    # (the DataPack.description setter rebuilds mcmeta with default formats).
    pack_meta = ctx.data.mcmeta.data.setdefault("pack", {})
    if not pack_meta.get("description"):
        pack_meta["description"] = (
            ctx.project_description or "Don't lose your equipment when dying"
        )

    out_dir = ctx.directory / "build"
    out_dir.mkdir(parents=True, exist_ok=True)
    # beet derives "zipped" from the .zip extension; save then rename to .jar.
    tmp_path = out_dir / f"{ctx.project_name}-{version}+26.1.2.zip"
    jar_path = out_dir / f"{ctx.project_name}-{version}+26.1.2.jar"
    ctx.data.save(path=tmp_path, overwrite=True)
    os.replace(tmp_path, jar_path)
