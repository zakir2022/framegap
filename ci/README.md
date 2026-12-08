`reticore-0.4.0.dev0-py3-none-any.whl` (built from reticore branch ml-finetune, commit ae7207e, which adds `reticore.ml`) is the shared core library, vendored here so CI can
install it while reticore has no public package. Replace it with a normal dependency
(`pip install reticore`) once reticore is on PyPI, and delete this folder.
