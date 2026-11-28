let entries = [];
let allTags = [];
let sortOrder = 'asc'; // Default sort order is ascending (A-Z)
console.log('search loaded');

// Fetch the JSON metadata
$.getJSON('./metadata.json', function (data) {
    entries = data;
    console.log('fetched metadata');
    // Compile unique tags and populate the dropdown
    compileTags(entries);
    populateTagDropdown();

    // Check if there's a search or tag query from the URL
    const query = getQueryParam('q');
    
    const tagQuery = getQueryParam('tag');

    // Set the search input to the query parameter value (if any)
    if (query) {
        $('#search-input').val(query); // Populate the search input field
    }
    
    if (query || tagQuery) {
        performSearchAndFilter(query, tagQuery);
    } else {
        displayEntries(entries);  // Display all entries if no search or tag filter
    }
});

// Event Listener for Search Input
$('#search-input').on('input', function () {
    const query = $(this).val().trim().toLowerCase();
    const selectedTag = getQueryParam('tag') || $('#tag-dropdown').val();  // Maintain selected tag
    performSearchAndFilter(query, selectedTag);    // Perform search with the tag applied
});

// Compile a list of unique tags from the metadata
function compileTags(entries) {
    const tagSet = new Set();
    entries.forEach(entry => {
        if (entry.tags && entry.tags.length > 0) {
            entry.tags.forEach(tag => tagSet.add(tag));
        }
    });
    allTags = Array.from(tagSet).sort(); // Sort tags alphabetically
}

// Populate the tag dropdown menu
function populateTagDropdown() {
    const $tagDropdown = $('#tag-dropdown');
    allTags.forEach(tag => {
        $tagDropdown.append($('<option>', {
            value: tag,
            text: tag
        }));
    });

    // Set the dropdown to the current tag (if any)
    const tagQuery = getQueryParam('tag');
    if (tagQuery) {
        $tagDropdown.val(tagQuery);
    }
}

// Handle tag selection from dropdown and update URL
$('#tag-dropdown').on('change', function () {
    const selectedTag = $(this).val();
    const query = $('#search-input').val().trim().toLowerCase();

    // Redirect to the archive page with the selected tag and existing search query
    redirectToArchive(query, selectedTag);
});

// Handle clearing the tag selection
$('#clear-tag-button').on('click', function () {
    $('#tag-dropdown').val('');  // Reset dropdown to default option
    $('#search-input').val('');  // Clear search input
    displayEntries(entries);  // Display all entries
    history.pushState(null, null, '/archive'); // Clear the URL parameters
});


// Sort entries by name
function sortEntries(entries) {
    return entries.sort((a, b) => {
        const nameA = a.name.toLowerCase();
        const nameB = b.name.toLowerCase();

        if (nameA < nameB) return sortOrder === 'asc' ? -1 : 1;
        if (nameA > nameB) return sortOrder === 'asc' ? 1 : -1;
        return 0;
    });
}

// Toggle sort order
$('#sort-toggle-button').on('click', function () {
    sortOrder = sortOrder === 'asc' ? 'desc' : 'asc';
    $(this).text(sortOrder === 'asc' ? 'Sort: A-Z' : 'Sort: Z-A');
    const query = $('#search-input').val().trim().toLowerCase();
    const selectedTag = $('#tag-dropdown').val();
    performSearchAndFilter(query, selectedTag);
});

// Display entries
function displayEntries(entries) {
    const sortedEntries = sortEntries(entries);
    const $archiveGrid = $('#archive-grid');
    $archiveGrid.empty(); // Clear existing content

    sortedEntries.forEach(entry => {
        if (!entry || !entry.url || !entry.name || !entry.image || !entry.description) {
            console.warn('Skipping incomplete entry:', entry);
            return;
        }
        console.log('displaying entry: ' + entry.name);
        const entryHtml = `
            <div class="archive-item">
                <a href="${entry.url}">
                    <div class="image-wrapper">
                        <div class="image-placeholder"></div>
                        <img src="${entry.image}" alt="${entry.name}" class="image-loaded" loading="lazy">
                    </div>
                </a>
                <h2><a href="${entry.url}">${entry.name}</a></h2>
                <p>${truncateText(entry.description, 80)}</p>
            </div>
        `;

        $archiveGrid.append(entryHtml);
    });

    // Ensure images load with a fade-in effect
    $('.image-loaded').each(function () {
        const $img = $(this);
        $img.on('load', function () {
            $(this).addClass('loaded'); // Add 'loaded' class to show the image
            $(this).siblings('.image-placeholder').fadeOut(); // Hide placeholder
        });

        // If image is cached, trigger the load event
        if (this.complete) {
            $img.trigger('load');
        }
    });
}


function truncateText(text, limit) {
    return text.length > limit ? text.substring(0, limit) + '...' : text;
}

// Perform search and filter by both query and tag
function performSearchAndFilter(query, tag) {
    const matchedEntries = entries.filter(entry => {
        const matchesQuery = query
            ? entry.name.toLowerCase().includes(query) ||
              entry.description.toLowerCase().includes(query) ||
              entry.tags.some(tagItem => tagItem.toLowerCase().includes(query))
            : true;
        
        const matchesTag = tag ? entry.tags.includes(tag) : true;

        return matchesQuery && matchesTag;
    });

    displayEntries(matchedEntries);
}

// Function to get URL parameter
function getQueryParam(param) {
    const urlParams = new URLSearchParams(window.location.search);
    return urlParams.get(param);
}

// Handle form submission (redirect to archive page with query and/or tag)
$('#search-form').on('submit', function (event) {
    event.preventDefault();  // Prevent default form submission
    const query = $('#search-input').val().trim().toLowerCase();
    const selectedTag = $('#tag-dropdown').val();
    redirectToArchive(query, selectedTag);  // Redirect to archive page with query and tag
});

// Function to redirect to the archive page with query and/or tag
function redirectToArchive(query = '', tag = '') {
    let archiveUrl = '/archive?';
    if (query) archiveUrl += `q=${encodeURIComponent(query)}&`;
    if (tag) archiveUrl += `tag=${encodeURIComponent(tag)}`;
    window.location.href = archiveUrl;
}
