# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Purpose

This directory contains an export of OpenAlex data - a single CSV file (`01_OpenAlex.csv`) with bibliographic metadata from academic publications related to hydrological forecasting using AI/ML.

## Data Format

The CSV file contains research publication data with the following key fields:

- **id**: OpenAlex work ID (URL)
- **display_name**: Publication title
- **doi**: DOI identifier
- **publication_date** and **publication_year**: When published
- **type**: Document type (article, etc.)
- **cited_by_count**: Citation count
- **fwci**: Field Weighted Citation Impact
- **authorships**: Nested arrays containing author information (names, ORCID IDs, institutions)
- **primary_location**: Source journal information (display_name, issn_l, type)
- **primary_topic**: Research topic classification
- **open_access**: OA status and license information
- **funders**: Funding agency information
- **corresponding_institution_ids**: Lead institution IDs

## Working with the Data

The CSV uses pipe-separated values within cells for array data (e.g., multiple authors, institutions). Fields like `authorships.author.display_name`, `authorships.institutions.display_name`, and `authorships.author.orcid` contain multiple values separated by `|`.

When analyzing this data:
- Use pandas for Python analysis: `df = pd.read_csv('01_OpenAlex.csv')`
- Split pipe-separated values when working with author/institution arrays
- OpenAlex IDs are URLs that can be used to fetch additional data from the OpenAlex API
- Institution IDs can be used to group by organization

## Data Source

OpenAlex is an open catalog of the global research system. For API documentation and field definitions, see: https://docs.openalex.org/
