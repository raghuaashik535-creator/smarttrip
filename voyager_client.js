/**
 * Voyager Frontend API Client
 *
 * JavaScript client for interacting with the Voyager travel planning backend API
 */

class VoyagerAPI {
    constructor(baseURL = 'http://localhost:5000/api') {
        this.baseURL = baseURL;
    }

    /**
     * Generate a personalized travel itinerary
     * @param {Object} itineraryRequest - The itinerary request parameters
     * @returns {Promise<Object>} - The generated itinerary
     */
    async generateItinerary(itineraryRequest) {
        try {
            const response = await fetch(`${this.baseURL}/itinerary`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(itineraryRequest)
            });

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Failed to generate itinerary');
            }

            return await response.json();
        } catch (error) {
            console.error('Error generating itinerary:', error);
            throw error;
        }
    }

    /**
     * Adapt an existing itinerary based on new conditions
     * @param {Object} originalItinerary - The original itinerary
     * @param {Object} newConditions - New weather, transport, and energy conditions
     * @returns {Promise<Object>} - The adapted itinerary
     */
    async adaptItinerary(originalItinerary, newConditions) {
        try {
            const requestData = {
                original_itinerary: originalItinerary,
                new_weather: newConditions.weather || {},
                new_transport: newConditions.transport || {},
                new_energy: newConditions.energy || 'medium'
            };

            const response = await fetch(`${this.baseURL}/itinerary/adapt`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(requestData)
            });

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Failed to adapt itinerary');
            }

            return await response.json();
        } catch (error) {
            console.error('Error adapting itinerary:', error);
            throw error;
        }
    }

    /**
     * Get list of supported destinations
     * @returns {Promise<Array>} - List of destination names
     */
    async getDestinations() {
        try {
            const response = await fetch(`${this.baseURL}/destinations`);

            if (!response.ok) {
                throw new Error('Failed to fetch destinations');
            }

            const data = await response.json();
            return data.destinations;
        } catch (error) {
            console.error('Error fetching destinations:', error);
            throw error;
        }
    }

    /**
     * Get activities for a specific destination
     * @param {string} destination - The destination name
     * @returns {Promise<Object>} - Activities organized by category
     */
    async getDestinationActivities(destination) {
        try {
            const response = await fetch(`${this.baseURL}/destinations/${encodeURIComponent(destination)}/activities`);

            if (!response.ok) {
                throw new Error('Failed to fetch destination activities');
            }

            return await response.json();
        } catch (error) {
            console.error('Error fetching destination activities:', error);
            throw error;
        }
    }

    /**
     * Health check for the API
     * @returns {Promise<Object>} - Health status
     */
    async healthCheck() {
        try {
            const response = await fetch(`${this.baseURL}/health`);

            if (!response.ok) {
                throw new Error('API health check failed');
            }

            return await response.json();
        } catch (error) {
            console.error('Health check failed:', error);
            throw error;
        }
    }
}

// Sample usage and helper functions
class VoyagerUI {
    constructor(apiClient = new VoyagerAPI()) {
        this.api = apiClient;
        this.currentItinerary = null;
        this.userProfile = null;
        this.initializeFormListeners();
    }

    /**
     * Initialize form event listeners
     */
    initializeFormListeners() {
        const budgetFlex = document.getElementById('budget_flex');
        const flexValue = document.getElementById('flex_value');
        if (budgetFlex) {
            budgetFlex.addEventListener('input', (e) => {
                flexValue.textContent = e.target.value;
            });
        }

        const intensity = document.getElementById('activity_intensity');
        const intensityValue = document.getElementById('intensity_value');
        if (intensity) {
            intensity.addEventListener('input', (e) => {
                intensityValue.textContent = e.target.value;
            });
        }
    }

    /**
     * Show profile modal
     */
    showProfileModal() {
        const modal = document.getElementById('profile-modal');
        if (modal) {
            modal.classList.remove('hidden');
            // Load saved profile if exists
            if (this.userProfile) {
                this.populateFormWithProfile(this.userProfile);
            }
        }
    }

    /**
     * Hide profile modal
     */
    hideProfileModal() {
        const modal = document.getElementById('profile-modal');
        if (modal) {
            modal.classList.add('hidden');
        }
    }

    /**
     * Save profile from form
     */
    saveProfile() {
        const profile = this.collectProfileFromForm();
        if (!this.validateProfile(profile)) {
            this.displayError('Please fill in all required fields');
            return;
        }

        this.userProfile = profile;
        localStorage.setItem('voyager_profile', JSON.stringify(profile));
        this.hideProfileModal();

        // Proceed to destination selection or generate itinerary
        this.generateItineraryFromProfile();
    }

    /**
     * Collect profile data from form
     */
    collectProfileFromForm() {
        const form = document.getElementById('profile-form');
        if (!form) return null;

        // Collect checkboxes
        const getCheckedValues = (name) => {
            const elements = form.querySelectorAll(`input[name="${name}"]:checked`);
            return Array.from(elements).map(el => el.value);
        };

        // Collect radio buttons
        const getRadioValue = (name) => {
            const element = form.querySelector(`input[name="${name}"]:checked`);
            return element ? element.value : '';
        };

        return {
            travel_goals: getCheckedValues('travel_goals'),
            total_budget: parseInt(document.getElementById('total_budget')?.value || 0),
            daily_spend_limit: parseInt(document.getElementById('daily_spend')?.value || 0),
            budget_flexibility: parseInt(document.getElementById('budget_flex')?.value || 5) / 10,
            travel_style: getRadioValue('travel_style'),
            interests: getCheckedValues('interests'),
            constraints: {
                mobility: document.getElementById('mobility')?.value || '',
                dietary_needs: getCheckedValues('dietary'),
                fear_factors: getCheckedValues('fears')
            },
            energy_profile: {
                chronotype: getRadioValue('chronotype'),
                activity_intensity: parseInt(document.getElementById('activity_intensity')?.value || 5)
            },
            companions: {
                type: getRadioValue('companions'),
                group_size: parseInt(document.getElementById('group_size')?.value || 1)
            }
        };
    }

    /**
     * Populate form with profile data
     */
    populateFormWithProfile(profile) {
        const form = document.getElementById('profile-form');
        if (!form || !profile) return;

        // Set checkboxes
        const setChecked = (name, values) => {
            form.querySelectorAll(`input[name="${name}"]`).forEach(el => {
                el.checked = values && values.includes(el.value);
            });
        };

        // Set radio buttons
        const setRadio = (name, value) => {
            const element = form.querySelector(`input[name="${name}"][value="${value}"]`);
            if (element) element.checked = true;
        };

        setChecked('travel_goals', profile.travel_goals);
        setChecked('interests', profile.interests);
        setChecked('dietary', profile.constraints?.dietary_needs);
        setChecked('fears', profile.constraints?.fear_factors);

        document.getElementById('total_budget').value = profile.total_budget || '';
        document.getElementById('daily_spend').value = profile.daily_spend_limit || '';
        document.getElementById('budget_flex').value = (profile.budget_flexibility || 0.5) * 10;
        document.getElementById('mobility').value = profile.constraints?.mobility || '';

        setRadio('travel_style', profile.travel_style);
        setRadio('chronotype', profile.energy_profile?.chronotype);
        setRadio('companions', profile.companions?.type);

        document.getElementById('activity_intensity').value = profile.energy_profile?.activity_intensity || 5;
        document.getElementById('group_size').value = profile.companions?.group_size || 1;

        // Update display values
        this.initializeFormListeners();
    }

    /**
     * Validate profile
     */
    validateProfile(profile) {
        if (!profile) return false;
        if (profile.travel_goals.length === 0) return false;
        if (profile.total_budget <= 0 || profile.daily_spend_limit <= 0) return false;
        if (profile.interests.length === 0) return false;
        if (!profile.travel_style) return false;
        if (!profile.companions.type) return false;
        return true;
    }

    /**
     * Generate itinerary using collected profile
     */
    async generateItineraryFromProfile() {
        const destination = await this.selectDestination();
        if (!destination) return;

        const days = await this.selectTripDuration();
        if (!days) return;

        const itineraryRequest = {
            destination: destination,
            days: days,
            budget: this.userProfile.total_budget,
            travel_style: this.userProfile.travel_style,
            interests: this.userProfile.interests,
            travelers: this.userProfile.companions.type,
            start_date: new Date().toISOString().split('T')[0],
            activity_pace: this.determinePace(this.userProfile.energy_profile.activity_intensity),
            dietary_preferences: this.userProfile.constraints.dietary_needs,
            accessibility_needs: this.userProfile.constraints.mobility ? [this.userProfile.constraints.mobility] : [],
            current_weather: { condition: 'sunny', temperature: 22 },
            user_energy: this.determineEnergyLevel(this.userProfile.energy_profile.activity_intensity)
        };

        await this.generateAndDisplayItinerary(itineraryRequest);
    }

    /**
     * Determine activity pace from intensity
     */
    determinePace(intensity) {
        if (intensity <= 3) return 'slow';
        if (intensity <= 7) return 'moderate';
        return 'fast';
    }

    /**
     * Determine energy level from intensity
     */
    determineEnergyLevel(intensity) {
        if (intensity <= 3) return 'low';
        if (intensity <= 7) return 'medium';
        return 'high';
    }

    /**
     * Select destination dialog
     */
    async selectDestination() {
        try {
            const destinations = await this.api.getDestinations();

            return new Promise((resolve) => {
                const html = `
                    <div class="fixed inset-0 z-50 bg-black/50 flex items-center justify-center p-4">
                        <div class="bg-white rounded-lg p-8 max-w-md w-full">
                            <h3 class="text-xl font-bold mb-4">Select Destination</h3>
                            <div class="space-y-2 mb-6">
                                ${destinations.map((dest, i) => `
                                    <button onclick="window.destinationSelect('${dest}')" class="w-full text-left p-3 border rounded-lg hover:bg-primary/10">
                                        📍 ${dest.charAt(0).toUpperCase() + dest.slice(1)}
                                    </button>
                                `).join('')}
                            </div>
                        </div>
                    </div>
                `;

                const temp = document.createElement('div');
                temp.innerHTML = html;
                document.body.appendChild(temp);

                window.destinationSelect = (dest) => {
                    temp.remove();
                    resolve(dest);
                };
            });
        } catch (error) {
            this.displayError('Failed to load destinations');
            return null;
        }
    }

    /**
     * Select trip duration dialog
     */
    async selectTripDuration() {
        return new Promise((resolve) => {
            const html = `
                <div class="fixed inset-0 z-50 bg-black/50 flex items-center justify-center p-4">
                    <div class="bg-white rounded-lg p-8 max-w-md w-full">
                        <h3 class="text-xl font-bold mb-4">How many days?</h3>
                        <div class="space-y-2 mb-6">
                            ${[1, 2, 3, 4, 5, 7, 10, 14].map(d => `
                                <button onclick="window.durationSelect(${d})" class="w-full p-3 border rounded-lg hover:bg-primary/10">
                                    ${d} day${d > 1 ? 's' : ''}
                                </button>
                            `).join('')}
                        </div>
                    </div>
                </div>
            `;

            const temp = document.createElement('div');
            temp.innerHTML = html;
            document.body.appendChild(temp);

            window.durationSelect = (days) => {
                temp.remove();
                resolve(days);
            };
        });
    }

    /**
     * Generate and display an itinerary
     * @param {Object} request - Itinerary request parameters
     */
    async generateAndDisplayItinerary(request) {
        try {
            console.log('Generating itinerary...', request);
            const itinerary = await this.api.generateItinerary(request);
            this.currentItinerary = itinerary;
            this.displayItinerary(itinerary);
            return itinerary;
        } catch (error) {
            this.displayError('Failed to generate itinerary: ' + error.message);
            throw error;
        }
    }

    /**
     * Adapt current itinerary based on new conditions
     * @param {Object} newConditions - New conditions (weather, transport, energy)
     */
    async adaptCurrentItinerary(newConditions) {
        if (!this.currentItinerary) {
            throw new Error('No current itinerary to adapt');
        }

        try {
            console.log('Adapting itinerary...', newConditions);
            const adaptedItinerary = await this.api.adaptItinerary(this.currentItinerary, newConditions);
            this.currentItinerary = adaptedItinerary;
            this.displayItinerary(adaptedItinerary, true);
            return adaptedItinerary;
        } catch (error) {
            this.displayError('Failed to adapt itinerary: ' + error.message);
            throw error;
        }
    }

    /**
     * Display itinerary in the UI
     * @param {Object} itinerary - The itinerary to display
     * @param {boolean} isAdapted - Whether this is an adapted version
     */
    displayItinerary(itinerary, isAdapted = false) {
        const container = document.getElementById('itinerary-container');
        if (!container) {
            console.log('Itinerary:', itinerary);
            return;
        }

        let html = `
            <div class="itinerary-result ${isAdapted ? 'adapted' : ''}">
                <h2>🏖️ Your ${itinerary.destination} Itinerary ${isAdapted ? '(Adapted)' : ''}</h2>
                <div class="itinerary-summary">
                    <p><strong>Total Cost:</strong> ${itinerary.total_estimated_cost}</p>
                    <p><strong>Duration:</strong> ${itinerary.days.length} days</p>
                </div>
        `;

        // Display alerts
        if (itinerary.alerts && itinerary.alerts.length > 0) {
            html += '<div class="alerts"><h3>⚠️ Alerts</h3><ul>';
            itinerary.alerts.forEach(alert => {
                html += `<li>${alert}</li>`;
            });
            html += '</ul></div>';
        }

        // Display day-by-day itinerary
        itinerary.days.forEach(day => {
            html += `
                <div class="day-itinerary">
                    <h3>Day ${day.day}</h3>
                    <div class="activities">
            `;

            day.activities.forEach(activity => {
                html += `
                    <div class="activity ${activity.time}">
                        <div class="activity-time">${activity.time}</div>
                        <div class="activity-content">
                            <h4>${activity.title}</h4>
                            <p>${activity.description}</p>
                            <div class="activity-details">
                                <span>📍 ${activity.location}</span>
                                <span>💰 ${activity.cost}</span>
                                <span>🚗 ${activity.travel_time}</span>
                            </div>
                        </div>
                    </div>
                `;
            });

            html += '</div></div>';
        });

        // Display recommendations
        if (itinerary.recommendations && itinerary.recommendations.length > 0) {
            html += '<div class="recommendations"><h3>💡 Recommendations</h3><ul>';
            itinerary.recommendations.forEach(rec => {
                html += `<li>${rec}</li>`;
            });
            html += '</ul></div>';
        }

        // Display alternative plans
        if (itinerary.alternative_plans && itinerary.alternative_plans.length > 0) {
            html += '<div class="alternatives"><h3>🔄 Alternative Plans</h3>';
            itinerary.alternative_plans.forEach(alt => {
                html += `
                    <div class="alternative-plan">
                        <h4>${alt.type.replace('_', ' ').toUpperCase()}</h4>
                        <p>${alt.description}</p>
                        <ul>
                            ${alt.adjustments.map(adj => `<li>${adj}</li>`).join('')}
                        </ul>
                        ${alt.estimated_savings ? `<p><strong>Estimated Savings:</strong> $${alt.estimated_savings}</p>` : ''}
                    </div>
                `;
            });
            html += '</div>';
        }

        html += '</div>';

        container.innerHTML = html;

        // Add adaptation controls if not adapted
        if (!isAdapted) {
            this.addAdaptationControls();
        }
    }

    /**
     * Add controls for adapting the current itinerary
     */
    addAdaptationControls() {
        const container = document.getElementById('itinerary-container');
        if (!container) return;

        const controlsHtml = `
            <div class="adaptation-controls">
                <h3>🔄 Adapt Itinerary</h3>
                <div class="control-group">
                    <label>Weather:</label>
                    <select id="weather-condition">
                        <option value="sunny">Sunny</option>
                        <option value="cloudy">Cloudy</option>
                        <option value="rain">Rain</option>
                        <option value="storm">Storm</option>
                    </select>
                    <input type="number" id="temperature" placeholder="Temperature (°C)" value="22">
                </div>
                <div class="control-group">
                    <label>Energy Level:</label>
                    <select id="energy-level">
                        <option value="high">High</option>
                        <option value="medium" selected>Medium</option>
                        <option value="low">Low</option>
                    </select>
                </div>
                <button onclick="voyagerUI.adaptItineraryFromUI()">Adapt Itinerary</button>
            </div>
        `;

        container.insertAdjacentHTML('beforeend', controlsHtml);
    }

    /**
     * Adapt itinerary using UI controls
     */
    async adaptItineraryFromUI() {
        const weatherCondition = document.getElementById('weather-condition').value;
        const temperature = parseInt(document.getElementById('temperature').value) || 22;
        const energyLevel = document.getElementById('energy-level').value;

        const newConditions = {
            weather: {
                condition: weatherCondition,
                temperature: temperature
            },
            energy: energyLevel
        };

        await this.adaptCurrentItinerary(newConditions);
    }

    /**
     * Display error message
     * @param {string} message - Error message to display
     */
    displayError(message) {
        const container = document.getElementById('itinerary-container');
        if (container) {
            container.innerHTML = `<div class="error">${message}</div>`;
        }
        console.error(message);
    }

    /**
     * Initialize the UI with sample data
     */
    async initialize() {
        try {
            // Check API health
            await this.api.healthCheck();
            console.log('✅ Voyager API is healthy');

            // Load destinations
            const destinations = await this.api.getDestinations();
            console.log('📍 Available destinations:', destinations);

            // Load saved profile if exists
            const savedProfile = localStorage.getItem('voyager_profile');
            if (savedProfile) {
                this.userProfile = JSON.parse(savedProfile);
                console.log('✅ Loaded saved profile');
            } else {
                // Show profile modal for first-time users
                this.showProfileModal();
            }

        } catch (error) {
            console.warn('API not available yet:', error.message);
        }
    }
}

// Global instance for easy access
let voyagerUI;

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    voyagerUI = new VoyagerUI();

    // Auto-initialize - load profile or show modal
    setTimeout(() => {
        voyagerUI.initialize();
    }, 500);
});

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { VoyagerAPI, VoyagerUI };
}