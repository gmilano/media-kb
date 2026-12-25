// Pass 149 instrument — the post-packager signer, four arms.
// Subcommands:
//   sign-progressive <in>  <out>                 sign a whole-file asset (the BEFORE arm)
//   sign-fragmented  <init> <frag_glob> <outdir> sign init+fragments (the AFTER arm)
//   validate-file    <file>
//   validate-frag    <init> <frag1> [frag2 ...]
// Prints `STATE=<validation_state>` and every validation status code, so a
// certificate-trust failure is never confused with a hash failure.

use std::path::{Path, PathBuf};

use anyhow::{bail, Result};
use c2pa::{Builder, Context, Reader, Settings};
use serde_json::json;

fn manifest_def() -> String {
    json!({
        "claim_generator_info": [{ "name": "globant-kb pass 149", "version": "1" }],
        "assertions": [{
            "label": "c2pa.actions",
            "data": { "actions": [{
                "action": "c2pa.created",
                "digitalSourceType": "http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"
            }]}
        }]
    })
    .to_string()
}

fn ctx() -> Result<std::sync::Arc<Context>> {
    let settings =
        Settings::new().with_toml(include_str!("../tests/fixtures/test_settings_p149.toml"))?;
    Ok(Context::new().with_settings(settings)?.into_shared())
}

fn report(reader: &Reader, label: &str) {
    println!("ARM={label}");
    println!("STATE={:?}", reader.validation_state());
    match reader.validation_status() {
        Some(st) if !st.is_empty() => {
            for s in st {
                println!(
                    "STATUS={} url={} explanation={}",
                    s.code(),
                    s.url().unwrap_or("-"),
                    s.explanation().unwrap_or("-")
                );
            }
        }
        _ => println!("STATUS=<none>"),
    }
}

fn main() -> Result<()> {
    let a: Vec<String> = std::env::args().collect();
    if a.len() < 3 {
        bail!("usage: p149_arms <subcommand> ...");
    }
    match a[1].as_str() {
        "sign-progressive" => {
            let c = ctx()?;
            let mut b = Builder::from_shared_context(&c).with_definition(manifest_def())?;
            b.sign_file(c.signer()?, &a[2], &a[3])?;
            println!("SIGNED_PROGRESSIVE={}", a[3]);
        }
        "sign-fragmented" => {
            let c = ctx()?;
            let mut b = Builder::from_shared_context(&c).with_definition(manifest_def())?;
            std::fs::create_dir_all(&a[4])?;
            b.sign_fragmented_files(
                c.signer()?,
                Path::new(&a[2]),
                Path::new(&a[3]),
                Path::new(&a[4]),
            )?;
            println!("SIGNED_FRAGMENTED={}", a[4]);
        }
        "validate-file" => {
            let c = ctx()?;
            match Reader::from_shared_context(&c).with_file(&a[2]) {
                Ok(r) => report(&r, "file"),
                Err(e) => println!("ARM=file\nSTATE=ReadError\nERROR={e}"),
            }
        }
        "validate-frag" => {
            let c = ctx()?;
            let frags: Vec<PathBuf> = a[3..].iter().map(PathBuf::from).collect();
            match Reader::from_shared_context(&c).with_fragmented_files(&a[2], &frags) {
                Ok(r) => report(&r, "fragmented"),
                Err(e) => println!("ARM=fragmented\nSTATE=ReadError\nERROR={e}"),
            }
        }
        other => bail!("unknown subcommand {other}"),
    }
    Ok(())
}
