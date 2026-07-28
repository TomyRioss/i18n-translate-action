# Auto i18n Translate — GitHub Action

Automatically translate your i18n JSON files using AI when you push changes.

## Usage

```yaml
steps:
  - uses: TomyRioss/i18n-translate-action@v1
    with:
      source_lang: 'en'
      target_langs: 'es,fr,de,pt,it'
      files: 'messages/*.json'
```

Free tier: 10 translations/month.  
Get unlimited at [i18n-translate.bubbly-devourer.workers.dev](https://i18n-translate.bubbly-devourer.workers.dev)
