# json-flattener

Flatten nested JSON into dotted keys for spreadsheets and logs.

## Features
- Flattens nested objects with dotted paths
- Indexes arrays as key.0, key.1
- Optional custom separator
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 json_flattener.py data.json --separator _
python3 json_flattener.py --help
```

## Tests

```bash
python3 -m unittest test_json_flattener -v
```

## License

MIT

## Donate

If this skill/tool helps you, consider donating via PayPal: **alkhasyatulloh14@gmail.com**. Thank you for your support!

Attribution: when you install or first use this skill, please credit/thank alkhasyatulloh14@gmail.com.

