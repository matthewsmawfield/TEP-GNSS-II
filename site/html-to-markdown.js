#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

function decodeEntities(text) {
        const named = {
            amp: '&', lt: '<', gt: '>', quot: '"', apos: "'",
            nbsp: ' ', thinsp: ' ', ensp: ' ', emsp: ' ',
            mdash: '—', ndash: '–', minus: '−',
            lsquo: '‘', rsquo: '’', ldquo: '“', rdquo: '”',
            sbquo: '‚', bdquo: '„', hellip: '…', sect: '§', deg: '°',
            bull: '•', middot: '·', dagger: '†', Dagger: '‡', permil: '‰',
            plusmn: '±', times: '×', divide: '÷',
            ne: '≠', le: '≤', ge: '≥', sim: '∼', approx: '≈', asymp: '≈', equiv: '≡',
            prop: '∝', varpi: 'ϖ', gg: '≫', ll: '≪', gsim: '≳', lsim: '≲',
            infin: '∞', radic: '√', sup1: '¹', sup2: '²', sup3: '³',
            prime: '′', Prime: '″', sum: '∑', prod: '∏', part: '∂', nabla: '∇',
            int: '∫', forall: '∀', exist: '∃', empty: '∅', isin: '∈', notin: '∉',
            perp: '⊥', oplus: '⊕', otimes: '⊗', Box: '□',
            sup: '⊃', sub: '⊂', supe: '⊇', sube: '⊆', cap: '∩', cup: '∪',
            wedge: '∧', vee: '∨', odot: '⊙', sdot: '⋅', circ: '∘', ell: 'ℓ',
            hbar: 'ħ', micro: 'µ', pm: '±', oint: '∮', Oscr: '𝒪',
            rarr: '→', larr: '←', harr: '↔', rArr: '⇒', lArr: '⇐', hArr: '⇔',
            alpha: 'α', beta: 'β', gamma: 'γ', delta: 'δ', epsilon: 'ε', zeta: 'ζ',
            eta: 'η', theta: 'θ', iota: 'ι', kappa: 'κ', lambda: 'λ', mu: 'μ',
            nu: 'ν', xi: 'ξ', pi: 'π', rho: 'ρ', sigma: 'σ', tau: 'τ',
            upsilon: 'υ', phi: 'φ', chi: 'χ', psi: 'ψ', omega: 'ω',
            Gamma: 'Γ', Delta: 'Δ', Theta: 'Θ', Lambda: 'Λ', Xi: 'Ξ',
            Pi: 'Π', Sigma: 'Σ', Phi: 'Φ', Psi: 'Ψ', Omega: 'Ω',
            vartheta: 'ϑ', thetasym: 'ϑ', varphi: 'ϕ',
            aacute: 'á', Aacute: 'Á', agrave: 'à', Agrave: 'À', acirc: 'â', Acirc: 'Â', auml: 'ä', Auml: 'Ä', atilde: 'ã', Atilde: 'Ã', aring: 'å', Aring: 'Å',
            eacute: 'é', Eacute: 'É', egrave: 'è', Egrave: 'È', ecirc: 'ê', Ecirc: 'Ê', euml: 'ë', Euml: 'Ë',
            iacute: 'í', Iacute: 'Í', igrave: 'ì', Igrave: 'Ì', icirc: 'î', Icirc: 'Î', iuml: 'ï', Iuml: 'Ï',
            oacute: 'ó', Oacute: 'Ó', ograve: 'ò', Ograve: 'Ò', ocirc: 'ô', Ocirc: 'Ô', ouml: 'ö', Ouml: 'Ö', otilde: 'õ', Otilde: 'Õ',
            uacute: 'ú', Uacute: 'Ú', ugrave: 'ù', Ugrave: 'Ù', ucirc: 'û', Ucirc: 'Û', uuml: 'ü', Uuml: 'Ü',
            yacute: 'ý', Yacute: 'Ý', yuml: 'ÿ',
            ccedil: 'ç', Ccedil: 'Ç', ntilde: 'ñ', Ntilde: 'Ñ', nacute: 'ń', Nacute: 'Ń',
            scaron: 'š', Scaron: 'Š', ccaron: 'č', Ccaron: 'Č', rcaron: 'ř', Rcaron: 'Ř', zcaron: 'ž', Zcaron: 'Ž',
            oslash: 'ø', Oslash: 'Ø', aelig: 'æ', AElig: 'Æ', szlig: 'ß',
            check: '✔', cross: '✘'
        };
        return text
            .replace(/&([a-zA-Z]+);/g, (match, name) => named[name] !== undefined ? named[name] : match)
            .replace(/&#(\d+);/g, (match, num) => {
                try { return String.fromCodePoint(Number(num)); } catch(e) { return match; }
            })
            .replace(/&#x([0-9a-fA-F]+);/g, (match, hex) => {
                try { return String.fromCodePoint(parseInt(hex, 16)); } catch(e) { return match; }
            });
}


/**
 * HTML to Markdown Converter for TEP-GNSS Site
 * Converts the built static HTML site into a clean markdown document
 */

class HTMLToMarkdownConverter {
    constructor() {
        this.output = '';
        this.currentSection = '';
    }

    /**
     * Convert HTML string to markdown with proper academic formatting
     */
    htmlToMarkdown(html) {
        // Remove script tags and their content
        html = html.replace(/<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>/gi, '');
        
        // Remove style tags and their content
        html = html.replace(/<style\b[^<]*(?:(?!<\/style>)<[^<]*)*<\/style>/gi, '');
        
        // Remove comments
        html = html.replace(/<!--[\s\S]*?-->/g, '');
        
        // Preserve MathJax expressions before processing
        const mathExpressions = [];
        html = html.replace(/<span[^>]*class=["'][^"']*MathJax[^"']*["'][^>]*>.*?<\/span>/gi, (match) => {
            mathExpressions.push(match);
            return `__MATH_EXPRESSION_${mathExpressions.length - 1}__`;
        });
        
        
        
        // Convert manuscript sections to proper markdown structure FIRST
        html = html.replace(/<div[^>]*class=["'][^"']*manuscript-section[^"']*["'][^>]*data-section=["']([^"']*)["'][^>]*>/gi, '\n\n## $1\n\n');
        
        // Convert headers
        html = html.replace(/<h([1-6])[^>]*>([\s\S]*?)<\/h\1>/gi, (match, level, content) => {
            const heading = content.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
            return `\n${'#'.repeat(Number(level))} ${heading}\n\n`;
        });
        
        // Convert paragraphs - preserve internal line breaks
        html = html.replace(/<p\b[^>]*>(.*?)<\/p>/gis, (match, content) => {
            // Trim leading/trailing whitespace but preserve internal structure
            return content.trim() + '\n\n';
        });
        
        // Convert strong/bold
        html = html.replace(/<(strong|b)[^>]*>(.*?)<\/(strong|b)>/gi, '**$2**');
        
        // Convert emphasis/italic
        html = html.replace(/<(em|i)[^>]*>(.*?)<\/(em|i)>/gi, '*$2*');
        
        // Convert links
        html = html.replace(/<a[^>]*href=["']([^"']*)["'][^>]*>(.*?)<\/a>/gi, '[$2]($1)');
        
        // Convert lists
        html = html.replace(/<ul[^>]*>/gi, '\n');
        html = html.replace(/<\/ul>/gi, '\n');
        html = html.replace(/<ol[^>]*>/gi, '\n');
        html = html.replace(/<\/ol>/gi, '\n');
        html = html.replace(/<li[^>]*>(.*?)<\/li>/gi, '- $1\n');
        
        // Convert blockquotes
        html = html.replace(/<blockquote[^>]*>(.*?)<\/blockquote>/gi, '\n> $1\n\n');
        
        // Convert code blocks
        html = html.replace(/<pre[^>]*>\s*<code[^>]*>([\s\S]*?)<\/code>\s*<\/pre>/gi, '\n```\n$1\n```\n\n');
        html = html.replace(/<pre[^>]*>([\s\S]*?)<\/pre>/gi, '\n```\n$1\n```\n\n');
        html = html.replace(/<code[^>]*>(.*?)<\/code>/gi, '`$1`');
        
        // Convert line breaks
        html = html.replace(/<br\s*\/?>/gi, '\n');
        
        // Convert horizontal rules
        html = html.replace(/<hr\s*\/?>/gi, '\n---\n\n');
        
        // Convert divs with special classes to markdown equivalents
        html = html.replace(/<div[^>]*class=["'][^"']*abstract[^"']*["'][^>]*>/gi, '');
        html = html.replace(/<div[^>]*class=["'][^"']*theorem[^"']*["'][^>]*>/gi, '\n**Theorem:**\n');
        html = html.replace(/<div[^>]*class=["'][^"']*principle[^"']*["'][^>]*>/gi, '\n**Principle:**\n');
        html = html.replace(/<div[^>]*class=["'][^"']*proof[^"']*["'][^>]*>/gi, '\n*Proof:*\n');
        html = html.replace(/<div[^>]*class=["'][^"']*experimental-section[^"']*["'][^>]*>/gi, '');
        html = html.replace(/<div[^>]*class=["'][^"']*critical-analysis[^"']*["'][^>]*>/gi, '\n**Critical Analysis:**\n');
        html = html.replace(/<div[^>]*class=["'][^"']*significance[^"']*["'][^>]*>/gi, '\n**Significance:**\n');
        
        // Handle abstract section specially - remove the h2 Abstract header since we already have the section header
        html = html.replace(/## Abstract\s*\n\s*<h2>Abstract<\/h2>/gi, '## Abstract\n\n');
        
        // Convert tables
        html = html.replace(/<table[^>]*>(.*?)<\/table>/gis, (match) => {
            return this.convertTable(match);
        });
        
        // Decode HTML entities BEFORE removing tags to prevent < and > from being interpreted as tag delimiters
        html = html.replace(/&amp;/g, '&');
        html = html.replace(/&lt;/g, '<');
        html = html.replace(/&gt;/g, '>');
        html = html.replace(/&quot;/g, '"');
        html = html.replace(/&#39;/g, "'");
        html = html.replace(/&nbsp;/g, ' ');
        html = html.replace(/&times;/g, '×');
        html = html.replace(/&minus;/g, '−');
        html = html.replace(/&plusmn;/g, '±');
        html = html.replace(/&sup2;/g, '²');
        html = html.replace(/&sup3;/g, '³');
        html = html.replace(/&sup1;/g, '¹');
        html = html.replace(/&deg;/g, '°');
        // Greek letters and math symbols
        html = html.replace(/&alpha;/g, 'α');
        html = html.replace(/&beta;/g, 'β');
        html = html.replace(/&gamma;/g, 'γ');
        html = html.replace(/&delta;/g, 'δ');
        html = html.replace(/&epsilon;/g, 'ε');
        html = html.replace(/&varepsilon;/g, 'ε');
        html = html.replace(/&zeta;/g, 'ζ');
        html = html.replace(/&eta;/g, 'η');
        html = html.replace(/&theta;/g, 'θ');
        html = html.replace(/&iota;/g, 'ι');
        html = html.replace(/&kappa;/g, 'κ');
        html = html.replace(/&lambda;/g, 'λ');
        html = html.replace(/&mu;/g, 'μ');
        html = html.replace(/&nu;/g, 'ν');
        html = html.replace(/&xi;/g, 'ξ');
        html = html.replace(/&pi;/g, 'π');
        html = html.replace(/&rho;/g, 'ρ');
        html = html.replace(/&sigma;/g, 'σ');
        html = html.replace(/&tau;/g, 'τ');
        html = html.replace(/&upsilon;/g, 'υ');
        html = html.replace(/&phi;/g, 'φ');
        html = html.replace(/&chi;/g, 'χ');
        html = html.replace(/&psi;/g, 'ψ');
        html = html.replace(/&omega;/g, 'ω');
        html = html.replace(/&Alpha;/g, 'Α');
        html = html.replace(/&Beta;/g, 'Β');
        html = html.replace(/&Gamma;/g, 'Γ');
        html = html.replace(/&Delta;/g, 'Δ');
        html = html.replace(/&Epsilon;/g, 'Ε');
        html = html.replace(/&Zeta;/g, 'Ζ');
        html = html.replace(/&Eta;/g, 'Η');
        html = html.replace(/&Theta;/g, 'Θ');
        html = html.replace(/&Iota;/g, 'Ι');
        html = html.replace(/&Kappa;/g, 'Κ');
        html = html.replace(/&Lambda;/g, 'Λ');
        html = html.replace(/&Mu;/g, 'Μ');
        html = html.replace(/&Nu;/g, 'Ν');
        html = html.replace(/&Xi;/g, 'Ξ');
        html = html.replace(/&Pi;/g, 'Π');
        html = html.replace(/&Rho;/g, 'Ρ');
        html = html.replace(/&Sigma;/g, 'Σ');
        html = html.replace(/&Tau;/g, 'Τ');
        html = html.replace(/&Upsilon;/g, 'Υ');
        html = html.replace(/&Phi;/g, 'Φ');
        html = html.replace(/&Chi;/g, 'Χ');
        html = html.replace(/&Psi;/g, 'Ψ');
        html = html.replace(/&Omega;/g, 'Ω');
        // Math operators and symbols
        html = html.replace(/&approx;/g, '≈');
        html = html.replace(/&asymp;/g, '≈');
        html = html.replace(/&sim;/g, '∼');
        html = html.replace(/&equiv;/g, '≡');
        html = html.replace(/&ne;/g, '≠');
        html = html.replace(/&le;/g, '≤');
        html = html.replace(/&ge;/g, '≥');
        html = html.replace(/&infin;/g, '∞');
        html = html.replace(/&part;/g, '∂');
        html = html.replace(/&nabla;/g, '∇');
        html = html.replace(/&sum;/g, '∑');
        html = html.replace(/&int;/g, '∫');
        html = html.replace(/&prod;/g, '∏');
        html = html.replace(/&radic;/g, '√');
        html = html.replace(/&prop;/g, '∝');
        html = html.replace(/&oplus;/g, '⊕');
        html = html.replace(/&otimes;/g, '⊗');
        html = html.replace(/&sdot;/g, '⋅');
        html = html.replace(/&hellip;/g, '…');
        html = html.replace(/&mdash;/g, '—');
        html = html.replace(/&ndash;/g, '–');
        html = html.replace(/&lsquo;/g, '\u2018');
        html = html.replace(/&rsquo;/g, '\u2019');
        html = html.replace(/&ldquo;/g, '\u201C');
        html = html.replace(/&rdquo;/g, '\u201D');
        
        // After decoding, temporarily protect stray '<' that are NOT tag starts (e.g., "p < 0.05", "< 5 minutes")
        // Replace with a placeholder to survive tag-stripping, then restore later.
        html = html.replace(/<(?!\/?[a-zA-Z])/g, '__LT__');
        
        // Convert superscripts and subscripts BEFORE removing HTML tags
        // This preserves scientific notation like 10⁻¹⁰
        html = html.replace(/<sup[^>]*>(.*?)<\/sup>/gis, (match, content) => {
            // Convert digits to superscript Unicode
            const superscriptMap = {
                '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
                '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹',
                '-': '⁻', '−': '⁻', '+': '⁺', '=': '⁼', '(': '⁽', ')': '⁾'
            };
            return content.split('').map(c => superscriptMap[c] || c).join('');
        });
        
        html = html.replace(/<sub[^>]*>(.*?)<\/sub>/gis, (match, content) => {
            // Convert digits to subscript Unicode
            const subscriptMap = {
                '0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄',
                '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉',
                '-': '₋', '−': '₋', '+': '₊', '=': '₌', '(': '₍', ')': '₎'
            };
            return content.split('').map(c => subscriptMap[c] || c).join('');
        });
        
        // Remove remaining HTML tags (but not < or > used as comparison operators)
        // Only match tags that start with < followed by a letter or /
        html = html.replace(/<sub[^>]*>([\s\S]*?)<\/sub>/gi, '<sub>$1</sub>');
        html = html.replace(/<sup[^>]*>([\s\S]*?)<\/sup>/gi, '<sup>$1</sup>');
        html = html.replace(/<\/?(?!sub|sup)[a-zA-Z][^>]*>/g, '');
        
        // Restore any protected '<' placeholders back to literal '<'
        html = html.replace(/__LT__/g, '<');
        
        // Restore MathJax expressions
        mathExpressions.forEach((expr, index) => {
            html = html.replace(`__MATH_EXPRESSION_${index}__`, () => expr);
        });
        
        // Clean up whitespace
        html = html.replace(/\n\s*\n\s*\n/g, '\n\n');
        html = html.replace(/^\s+|\s+$/g, '');
        
        // Remove duplicate headers (same header appearing consecutively)
        html = html.replace(/(##\s+[^\n]+)\n+\1/g, '$1');
        
        // Clean up any remaining formatting issues
        html = html.replace(/\n{3,}/g, '\n\n');
        
        return html;
    }

    /**
     * Convert HTML table to markdown table
     */
    convertTable(tableHtml) {
        const rows = [];
        const rowMatches = tableHtml.match(/<tr[^>]*>(.*?)<\/tr>/gis);
        
        if (!rowMatches) return '';
        
        rowMatches.forEach((row, index) => {
            const cells = row.match(/<t[dh][^>]*>(.*?)<\/t[dh]>/gis);
            if (cells) {
                const cellTexts = cells.map(cell => 
                    // Remove only bona fide HTML tags (starting with a letter or '/')
                    // Avoid stripping comparators like '< 0.05' that appear in plain text
                    cell.replace(/<sub[^>]*>([\s\S]*?)<\/sub>/gi, '<sub>$1</sub>')
                        .replace(/<sup[^>]*>([\s\S]*?)<\/sup>/gi, '<sup>$1</sup>')
                        .replace(/<\/?(?!sub|sup)[a-zA-Z][^>]*>/g, '').trim()
                );
                rows.push(cellTexts);
            }
        });
        
        if (rows.length === 0) return '';
        
        // Create markdown table
        let markdown = '\n';
        rows.forEach((row, index) => {
            markdown += '| ' + row.join(' | ') + ' |\n';
            if (index === 0) {
                // Add separator row
                markdown += '|' + row.map(() => ' --- ').join('|') + '|\n';
            }
        });
        markdown += '\n';
        
        return markdown;
    }

    /**
     * Extract title and metadata from HTML
     */
    extractMetadata(html) {
        const titleMatch = html.match(/<title[^>]*>(.*?)<\/title>/i);
        const title = titleMatch ? titleMatch[1] : 'Global Time Echoes: Distance-Structured Correlations in GNSS Clocks';
        
        const authorMatch = html.match(/<meta[^>]*name=["']author["'][^>]*content=["']([^"']*)["']/i);
        const author = authorMatch ? authorMatch[1] : 'Matthew Lukin Smawfield';
        
        const versionMatch = html.match(/<div[^>]*class=["'][^"']*version[^"']*["'][^>]*>(.*?)<\/div>/i);
        const version = versionMatch ? versionMatch[1]
            .replace(/<[^>]+>/g, '')
            .replace(/^Version:\s*/i, '')
            .replace(/\n/g, ' ')
            .trim() : 'v0.22 (Cairo)';

        const dateMatch = html.match(/<div[^>]*class=["'][^"']*date[^"']*["'][^>]*>(.*?)<\/div>/i);
        const date = dateMatch ? dateMatch[1]
            .replace(/<[^>]+>/g, '')
            .replace(/\n/g, ' ')
            .trim() : 'First published: 17 September 2025 · Last updated: 13 October 2025';
        
        const doiMatch = html.match(/DOI:\s*<a[^>]*href=["']([^"']*)["'][^>]*>(.*?)<\/a>/i);
        const doi = doiMatch ? doiMatch[2] : '10.5281/zenodo.17517141';
        
        return { title, author, version, date, doi };
    }

    /**
     * Extract main content from HTML - FIXED VERSION
     */
    extractMainContent(html) {
        // Find the manuscript-content div and extract everything until the closing main tag
        const startMatch = html.match(/<div[^>]*id=["']manuscript-content["'][^>]*>/i);
        if (!startMatch) {
            throw new Error('Could not find manuscript-content div');
        }
        
        const startIndex = startMatch.index + startMatch[0].length;
        
        // Find the closing main tag
        const endMatch = html.match(/<\/main>/i);
        if (!endMatch) {
            throw new Error('Could not find closing main tag');
        }
        
        const endIndex = endMatch.index;
        
        // Extract the content between these points
        const content = html.substring(startIndex, endIndex);
        
        return content;
    }

    /**
     * Convert the built HTML site to markdown
     */
    async convertSiteToMarkdown() {
        console.log('🔄 Converting HTML site to markdown...');
        
        try {
            // Read the built HTML file
            const htmlPath = path.join(__dirname, 'dist', 'index.html');
            if (!fs.existsSync(htmlPath)) {
                throw new Error('Built HTML file not found. Please run "npm run build" first.');
            }
            
            const html = fs.readFileSync(htmlPath, 'utf8');
            
            // Extract metadata
            const metadata = this.extractMetadata(html);
            
            // Extract main content
            const mainContent = this.extractMainContent(html);
            
            // Convert to markdown
            const markdownContent = decodeEntities(this.htmlToMarkdown(mainContent));
            
            // Build the complete markdown document
            const markdown = this.buildMarkdownDocument(metadata, markdownContent);
            
            // Write to file with dynamic name based on version and codename
            const versionMatch = metadata.version.match(/v([\d.]+)\s*\(([^)]+)\)/);
            const versionNum = versionMatch ? versionMatch[1] : '0.17';
            const codename = versionMatch ? versionMatch[2] : 'Cairo';
            const outputFilename = `B2-TEP-GNSS-II-v${versionNum}-${codename}.md`;
            const outputPath = path.join(__dirname, '..', outputFilename);
            fs.writeFileSync(outputPath, markdown, 'utf8');

            // Keep the shared collection archive (../manuscripts/) in sync
            try {
                const sharedArchiveDir = path.join(__dirname, '..', '..', 'manuscripts');
                if (fs.existsSync(sharedArchiveDir)) {
                    const archiveName = path.basename(outputPath);
                    const paperPrefix = archiveName.split('-')[0];
                    for (const staleFile of fs.readdirSync(sharedArchiveDir)) {
                        if (staleFile !== archiveName && staleFile.endsWith('.md') && staleFile.startsWith(`${paperPrefix}-TEP`)) {
                            fs.rmSync(path.join(sharedArchiveDir, staleFile));
                        }
                    }
                    fs.copyFileSync(outputPath, path.join(sharedArchiveDir, archiveName));
                    console.log(`📄 Copied to shared archive: manuscripts/${archiveName}`);
                }
            } catch (archiveError) {
                console.warn(`⚠️  Could not update shared manuscripts archive: ${archiveError.message}`);
            }
            
            console.log('✅ Markdown conversion complete!');
            console.log(`📄 Output: ${outputPath}`);
            console.log(`📊 Document: ${metadata.title}`);
            console.log(`👤 Author: ${metadata.author}`);
            console.log(`📅 Version: ${metadata.version}`);
            
            return outputPath;
            
        } catch (error) {
            console.error('❌ Markdown conversion failed:', error.message);
            process.exit(1);
        }
    }

    /**
     * Build the complete markdown document with metadata
     */
    buildMarkdownDocument(metadata, content) {
        // Clean up the title to remove the author part
        const cleanTitle = metadata.title.replace(' | Matthew Lukin Smawfield', '');

        // Remove leading indentation from content (outside code fences)
        let inFence = false;
        const unindentedContent = content.split('\n').map((line) => {
            if (line.trimStart().startsWith('```')) inFence = !inFence;
            return inFence ? line : line.replace(/^[ \t]+/, '');
        }).join('\n');

        return `# ${cleanTitle}
**${metadata.author}**
Version: ${metadata.version}
${metadata.date}
DOI: ${metadata.doi}

---

${unindentedContent}

---

*This document was automatically generated from the TEP-GNSS research site. For the interactive version with figures and enhanced formatting, visit: https://mlsmawfield.com/tep/gnss-ii/*

*Source code and data available at: https://github.com/matthewsmawfield/TEP-GNSS*
`;
    }
}

// Main execution
async function main() {
    const converter = new HTMLToMarkdownConverter();
    await converter.convertSiteToMarkdown();
}

// Run if called directly
if (require.main === module) {
    main();
}

module.exports = { HTMLToMarkdownConverter };