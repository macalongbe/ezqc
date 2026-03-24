# ezqc - Easy QC

Automated test case generation from product manuals.

## Overview

This project aims to:
1. Extract figures/diagrams from product manuals (PDF)
2. Generate GDS files from figures using gdstk
3. Associate API documentation with GDS files
4. Create complete test cases: Python code + input GDS + expected output GDS

## Workflow

```
Product Manual (PDF)
    └── Phase 1: Extract all figures
            └── Phase 2: Generate GDS from figures (gdstk)
                    └── Phase 3: Associate APIs with GDS files
                            └── Phase 4: Complete test cases
```

## License

MIT
